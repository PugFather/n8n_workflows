#!/usr/bin/env python3
"""
Refine Large Categories Script
Further subdivides categories with more than 150 files into smaller subcategories
"""

import os
import shutil
import re
from pathlib import Path

def subdivide_ai_workflows(ai_folder):
    """Subdivide AI workflows into more specific categories"""
    files = [f for f in os.listdir(ai_folder) if f.endswith('.json')]
    
    subcategories = {
        'AI_Agents_and_Chatbots': [],
        'AI_Content_Creation': [],
        'AI_Data_Analysis': [],
        'AI_Image_and_Vision': [],
        'AI_Language_Models': [],
        'AI_Automation_Tools': []
    }
    
    for filename in files:
        filename_lower = filename.lower()
        
        # AI Agents and Chatbots
        if any(term in filename_lower for term in ['agent', 'chatbot', 'chat', 'assistant', 'bot']):
            subcategories['AI_Agents_and_Chatbots'].append(filename)
        # AI Content Creation
        elif any(term in filename_lower for term in ['content', 'writing', 'blog', 'article', 'summary', 'generation']):
            subcategories['AI_Content_Creation'].append(filename)
        # AI Data Analysis
        elif any(term in filename_lower for term in ['analysis', 'analyze', 'data', 'insight', 'research', 'sentiment']):
            subcategories['AI_Data_Analysis'].append(filename)
        # AI Image and Vision
        elif any(term in filename_lower for term in ['image', 'vision', 'photo', 'picture', 'visual', 'screenshot']):
            subcategories['AI_Image_and_Vision'].append(filename)
        # AI Language Models (specific models)
        elif any(term in filename_lower for term in ['gpt', 'openai', 'deepseek', 'claude', 'gemini', 'llm', 'model']):
            subcategories['AI_Language_Models'].append(filename)
        # AI Automation Tools (general AI automation)
        else:
            subcategories['AI_Automation_Tools'].append(filename)
    
    return subcategories

def subdivide_numbered_workflows(numbered_folder):
    """Subdivide numbered workflows into numerical ranges"""
    files = [f for f in os.listdir(numbered_folder) if f.endswith('.json')]
    
    subcategories = {
        'Workflows_001_to_100': [],
        'Workflows_101_to_300': [],
        'Workflows_301_to_600': [],
        'Workflows_601_to_1000': [],
        'Workflows_1001_to_1500': [],
        'Workflows_1501_to_2000': [],
        'Workflows_2001_to_3000': [],
        'Workflows_3001_to_4000': [],
        'Workflows_4000_plus': [],
        'General_and_Named_Workflows': []
    }
    
    for filename in files:
        # Extract number from filename
        number_match = re.match(r'^(\d+)_', filename)
        if number_match:
            num = int(number_match.group(1))
            if num <= 100:
                subcategories['Workflows_001_to_100'].append(filename)
            elif num <= 300:
                subcategories['Workflows_101_to_300'].append(filename)
            elif num <= 600:
                subcategories['Workflows_301_to_600'].append(filename)
            elif num <= 1000:
                subcategories['Workflows_601_to_1000'].append(filename)
            elif num <= 1500:
                subcategories['Workflows_1001_to_1500'].append(filename)
            elif num <= 2000:
                subcategories['Workflows_1501_to_2000'].append(filename)
            elif num <= 3000:
                subcategories['Workflows_2001_to_3000'].append(filename)
            elif num <= 4000:
                subcategories['Workflows_3001_to_4000'].append(filename)
            else:
                subcategories['Workflows_4000_plus'].append(filename)
        else:
            # Non-numbered workflow files
            subcategories['General_and_Named_Workflows'].append(filename)
    
    return subcategories

def create_subcategories(base_folder, subcategories, parent_name):
    """Create subcategory folders and move files"""
    
    print(f"\nSubdividing {parent_name}:")
    print("-" * 40)
    
    for subcat_name, files in subcategories.items():
        if not files:  # Skip empty subcategories
            continue
            
        # Create subcategory folder
        subcat_path = os.path.join(base_folder, subcat_name)
        os.makedirs(subcat_path, exist_ok=True)
        
        # Move files to subcategory
        moved_count = 0
        for filename in files:
            source_path = os.path.join(base_folder, filename)
            target_path = os.path.join(subcat_path, filename)
            
            try:
                if os.path.exists(source_path):
                    shutil.move(source_path, target_path)
                    moved_count += 1
            except Exception as e:
                print(f"Error moving {filename}: {e}")
        
        print(f"✓ {subcat_name}: {moved_count} files")

def main():
    """Main function to refine large categories"""
    
    organized_dir = "./organized_workflows"
    
    if not os.path.exists(organized_dir):
        print("Error: organized_workflows directory not found!")
        return
    
    print("Refining Large Categories Script")
    print("=" * 50)
    
    # Subdivide AI_and_LLM_Workflows (553 files)
    ai_folder = os.path.join(organized_dir, "AI_and_LLM_Workflows")
    if os.path.exists(ai_folder):
        ai_subcategories = subdivide_ai_workflows(ai_folder)
        create_subcategories(ai_folder, ai_subcategories, "AI_and_LLM_Workflows")
    
    # Subdivide Numbered_and_General_Workflows (980 files)
    numbered_folder = os.path.join(organized_dir, "Numbered_and_General_Workflows")
    if os.path.exists(numbered_folder):
        numbered_subcategories = subdivide_numbered_workflows(numbered_folder)
        create_subcategories(numbered_folder, numbered_subcategories, "Numbered_and_General_Workflows")
    
    # Clean up any remaining loose files in parent directories
    for folder in [ai_folder, numbered_folder]:
        if os.path.exists(folder):
            remaining_files = [f for f in os.listdir(folder) if f.endswith('.json')]
            if remaining_files:
                print(f"\nWarning: {len(remaining_files)} files remaining in {os.path.basename(folder)}")
    
    print("\n✓ Large category refinement complete!")
    print("\nFinal structure summary:")
    print("=" * 50)
    
    # Print final summary
    for category_dir in sorted(os.listdir(organized_dir)):
        category_path = os.path.join(organized_dir, category_dir)
        if os.path.isdir(category_path):
            subdirs = [d for d in os.listdir(category_path) if os.path.isdir(os.path.join(category_path, d))]
            files = [f for f in os.listdir(category_path) if f.endswith('.json')]
            
            if subdirs:
                print(f"{category_dir}: {len(subdirs)} subcategories")
                for subdir in sorted(subdirs):
                    subdir_path = os.path.join(category_path, subdir)
                    subfiles = [f for f in os.listdir(subdir_path) if f.endswith('.json')]
                    print(f"  └─ {subdir}: {len(subfiles)} files")
            else:
                print(f"{category_dir}: {len(files)} files")

if __name__ == "__main__":
    main()
