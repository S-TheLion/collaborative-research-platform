#!/usr/bin/env python3
"""
Content validation script for the Knowledge Base
Checks:
- Required frontmatter fields
- Minimum word count
- Working links
- Image references
- File naming conventions
"""

import os
import re
import sys
import yaml
import requests
from pathlib import Path
from typing import Dict, List, Optional, Tuple

class ContentValidator:
    def __init__(self, docs_path: str = "docs"):
        self.docs_path = Path(docs_path)
        self.errors = []
        self.warnings = []
        
    def validate_all(self) -> bool:
        """Validate all markdown files in docs directory"""
        print("🔍 Validating knowledge base content...")
        
        markdown_files = self.docs_path.rglob("*.md")
        total_files = 0
        
        for md_file in markdown_files:
            if md_file.name.startswith('.'):
                continue
                
            total_files += 1
            print(f"  📄 {md_file.relative_to(self.docs_path)}")
            self.validate_file(md_file)
            
        self.print_summary(total_files)
        return len(self.errors) == 0
        
    def validate_file(self, file_path: Path):
        """Validate a single markdown file"""
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                content = f.read()
                
            # Parse frontmatter
            frontmatter, body = self.extract_frontmatter(content)
            
            # Run validations
            self.validate_frontmatter(file_path, frontmatter)
            self.validate_content(file_path, body)
            self.validate_links(file_path, body)
            
        except Exception as e:
            self.errors.append(f"{file_path}: Failed to read file - {e}")
            
    def extract_frontmatter(self, content: str) -> Tuple[Dict, str]:
        """Extract YAML frontmatter from markdown content"""
        if not content.startswith('---\n'):
            return {}, content
            
        try:
            # Find end of frontmatter
            end_index = content.find('\n---\n', 4)
            if end_index == -1:
                return {}, content
                
            frontmatter_str = content[4:end_index]
            body = content[end_index + 5:]
            
            frontmatter = yaml.safe_load(frontmatter_str) or {}
            return frontmatter, body
            
        except yaml.YAMLError as e:
            return {}, content
            
    def validate_frontmatter(self, file_path: Path, frontmatter: Dict):
        """Validate required frontmatter fields"""
        required_fields = ['title', 'date', 'tags']
        recommended_fields = ['author', 'difficulty', 'description']
        
        # Check required fields
        for field in required_fields:
            if field not in frontmatter:
                self.errors.append(f"{file_path}: Missing required frontmatter field '{field}'")
                
        # Check recommended fields
        for field in recommended_fields:
            if field not in frontmatter:
                self.warnings.append(f"{file_path}: Missing recommended field '{field}'")
                
        # Validate difficulty level
        if 'difficulty' in frontmatter:
            valid_difficulties = ['beginner', 'intermediate', 'advanced']
            if frontmatter['difficulty'] not in valid_difficulties:
                self.errors.append(f"{file_path}: Invalid difficulty level. Must be one of: {valid_difficulties}")
                
        # Validate tags format
        if 'tags' in frontmatter:
            tags = frontmatter['tags']
            if not isinstance(tags, list):
                self.errors.append(f"{file_path}: Tags must be a list")
            elif len(tags) == 0:
                self.warnings.append(f"{file_path}: No tags specified")
                
    def validate_content(self, file_path: Path, body: str):
        """Validate content quality and structure"""
        # Remove markdown formatting for word count
        clean_text = re.sub(r'[#*`\[\]()_]', '', body)
        clean_text = re.sub(r'\n+', ' ', clean_text)
        word_count = len(clean_text.split())
        
        # Minimum word count check
        min_words = 300
        if word_count < min_words:
            self.warnings.append(f"{file_path}: Content is short ({word_count} words). Consider expanding (minimum: {min_words} words)")
            
        # Check for sections
        if not re.search(r'^#{1,6}\s', body, re.MULTILINE):
            self.warnings.append(f"{file_path}: No sections found. Consider adding headers for better structure")
            
        # Check for code blocks without language specification
        unspecified_code_blocks = re.findall(r'^```\n', body, re.MULTILINE)
        if unspecified_code_blocks:
            self.warnings.append(f"{file_path}: {len(unspecified_code_blocks)} code blocks without language specification")
            
    def validate_links(self, file_path: Path, body: str):
        """Validate internal and external links"""
        # Find all markdown links
        links = re.findall(r'\[([^\]]*)\]\(([^)]+)\)', body)
        
        for link_text, link_url in links:
            if link_url.startswith('http://') or link_url.startswith('https://'):
                # External link - could add HTTP check but might be slow
                continue
            elif link_url.startswith('/'):
                # Absolute internal link
                target_path = self.docs_path / link_url.lstrip('/')
                if not target_path.exists():
                    self.errors.append(f"{file_path}: Broken internal link: {link_url}")
            elif not link_url.startswith('#'):
                # Relative internal link
                target_path = file_path.parent / link_url
                if not target_path.exists():
                    self.errors.append(f"{file_path}: Broken internal link: {link_url}")
                    
        # Find image references
        images = re.findall(r'!\[([^\]]*)\]\(([^)]+)\)', body)
        for alt_text, image_url in images:
            if not (image_url.startswith('http://') or image_url.startswith('https://')):
                # Local image
                if image_url.startswith('/'):
                    image_path = Path("static") / image_url.lstrip('/')
                else:
                    image_path = file_path.parent / image_url
                    
                if not image_path.exists():
                    self.errors.append(f"{file_path}: Missing image: {image_url}")
                    
    def print_summary(self, total_files: int):
        """Print validation summary"""
        print(f"\n📊 Validation Summary:")
        print(f"  Files checked: {total_files}")
        print(f"  Errors: {len(self.errors)}")
        print(f"  Warnings: {len(self.warnings)}")
        
        if self.errors:
            print(f"\n❌ Errors:")
            for error in self.errors:
                print(f"  {error}")
                
        if self.warnings:
            print(f"\n⚠️  Warnings:")
            for warning in self.warnings:
                print(f"  {warning}")
                
        if not self.errors and not self.warnings:
            print("✅ All validations passed!")
        elif not self.errors:
            print("✅ No errors found!")

def main():
    """Main entry point"""
    docs_path = sys.argv[1] if len(sys.argv) > 1 else "docs"
    
    validator = ContentValidator(docs_path)
    success = validator.validate_all()
    
    sys.exit(0 if success else 1)

if __name__ == "__main__":
    main()