#!/usr/bin/env python3
"""
Final Refinement Script
Handles remaining categories with more than 120 files
"""

import os
import shutil
import re
from pathlib import Path

def split_large_folder(folder_path, target_size=100):
    """Split a folder with many files into numbered subfolders"""
    files = [f for f in os.listdir(folder_path) if f.endswith('.json')]
    
    if len(files) <= target_size:
        return  # No need to split
    
    # Sort files alphabetically for consistent grouping
    files.sort()
    
    # Calculate number of subfolders needed
    num_folders = (len(files) + target_size - 1) // target_size
    
    folder_name = os.path.basename(folder_path)
    
    for i in range(num_folders):
        start_idx = i * target_size
        end_idx = min((i + 1) * target_size, len(files))
        subfolder_files = files[start_idx:end_idx]
        
        # Create subfolder name
        subfolder_name = f"{folder_name}_Part_{i+1:02d}"
        subfolder_path = os.path.join(folder_path, subfolder_name)
        os.makedirs(subfolder_path, exist_ok=True)
        
        # Move files to subfolder
        moved_count = 0
        for filename in subfolder_files:
            source_path = os.path.join(folder_path, filename)
            target_path = os.path.join(subfolder_path, filename)
            
            try:
                if os.path.exists(source_path):
                    shutil.move(source_path, target_path)
                    moved_count += 1
            except Exception as e:
                print(f"Error moving {filename}: {e}")
        
        print(f"✓ Created {subfolder_name}: {moved_count} files")

def split_workflows_2001_to_3000(folder_path):
    """Split the large 2001-3000 range into smaller ranges"""
    files = [f for f in os.listdir(folder_path) if f.endswith('.json')]
    
    subcategories = {
        'Workflows_2001_to_2200': [],
        'Workflows_2201_to_2400': [],
        'Workflows_2401_to_2600': [],
        'Workflows_2601_to_2800': [],
        'Workflows_2801_to_3000': []
    }
    
    for filename in files:
        number_match = re.match(r'^(\d+)_', filename)
        if number_match:
            num = int(number_match.group(1))
            if 2001 <= num <= 2200:
                subcategories['Workflows_2001_to_2200'].append(filename)
            elif 2201 <= num <= 2400:
                subcategories['Workflows_2201_to_2400'].append(filename)
            elif 2401 <= num <= 2600:
                subcategories['Workflows_2401_to_2600'].append(filename)
            elif 2601 <= num <= 2800:
                subcategories['Workflows_2601_to_2800'].append(filename)
            elif 2801 <= num <= 3000:
                subcategories['Workflows_2801_to_3000'].append(filename)
    
    # Create subfolders and move files
    for subcat_name, subcat_files in subcategories.items():
        if not subcat_files:
            continue
        
        subcat_path = os.path.join(folder_path, subcat_name)
        os.makedirs(subcat_path, exist_ok=True)
        
        moved_count = 0
        for filename in subcat_files:
            source_path = os.path.join(folder_path, filename)
            target_path = os.path.join(subcat_path, filename)
            
            try:
                if os.path.exists(source_path):
                    shutil.move(source_path, target_path)
                    moved_count += 1
            except Exception as e:
                print(f"Error moving {filename}: {e}")
        
        print(f"✓ Created {subcat_name}: {moved_count} files")

def main():
    """Main function for final refinement"""
    
    organized_dir = "./organized_workflows"
    
    print("Final Refinement Script")
    print("=" * 50)
    
    # Handle specific large categories
    categories_to_check = [
        ("AI_and_LLM_Workflows", "AI_Agents_and_Chatbots"),
        ("AI_and_LLM_Workflows", "AI_Automation_Tools"),
        ("Numbered_and_General_Workflows", "Workflows_3001_to_4000"),
        ("Miscellaneous_Workflows", None)
    ]
    
    for parent, child in categories_to_check:
        if child:
            folder_path = os.path.join(organized_dir, parent, child)
        else:
            folder_path = os.path.join(organized_dir, parent)
        
        if os.path.exists(folder_path):
            files = [f for f in os.listdir(folder_path) if f.endswith('.json')]
            if len(files) > 120:
                print(f"\nSplitting {parent}/{child if child else parent} ({len(files)} files):")
                print("-" * 40)
                split_large_folder(folder_path, target_size=100)
    
    # Handle the special case of Workflows_2001_to_3000
    workflows_2001_3000_path = os.path.join(organized_dir, "Numbered_and_General_Workflows", "Workflows_2001_to_3000")
    if os.path.exists(workflows_2001_3000_path):
        files = [f for f in os.listdir(workflows_2001_3000_path) if f.endswith('.json')]
        if len(files) > 120:
            print(f"\nSplitting Workflows_2001_to_3000 ({len(files)} files):")
            print("-" * 40)
            split_workflows_2001_to_3000(workflows_2001_3000_path)
    
    print("\n✓ Final refinement complete!")
    
    # Print final summary with file counts
    print("\nFinal Organization Summary:")
    print("=" * 60)
    
    total_folders = 0
    total_files = 0
    
    for category_dir in sorted(os.listdir(organized_dir)):
        category_path = os.path.join(organized_dir, category_dir)
        if not os.path.isdir(category_path):
            continue
        
        subdirs = [d for d in os.listdir(category_path) if os.path.isdir(os.path.join(category_path, d))]
        direct_files = [f for f in os.listdir(category_path) if f.endswith('.json')]
        
        if subdirs:
            print(f"\n📁 {category_dir}:")
            total_folders += 1
            
            for subdir in sorted(subdirs):
                subdir_path = os.path.join(category_path, subdir)
                subfiles = [f for f in os.listdir(subdir_path) if f.endswith('.json')]
                subsubdirs = [d for d in os.listdir(subdir_path) if os.path.isdir(os.path.join(subdir_path, d))]
                
                if subsubdirs:
                    print(f"  📂 {subdir}:")
                    total_folders += 1
                    for subsubdir in sorted(subsubdirs):
                        subsubdir_path = os.path.join(subdir_path, subsubdir)
                        subsubfiles = [f for f in os.listdir(subsubdir_path) if f.endswith('.json')]
                        print(f"    └─ {subsubdir}: {len(subsubfiles)} files")
                        total_folders += 1
                        total_files += len(subsubfiles)
                else:
                    print(f"  └─ {subdir}: {len(subfiles)} files")
                    total_folders += 1
                    total_files += len(subfiles)
        else:
            print(f"\n📁 {category_dir}: {len(direct_files)} files")
            total_folders += 1
            total_files += len(direct_files)
    
    print(f"\n" + "=" * 60)
    print(f"📊 SUMMARY:")
    print(f"   Total Folders: {total_folders}")
    print(f"   Total Files: {total_files}")
    print(f"   Average Files per Folder: {total_files/total_folders:.1f}")

if __name__ == "__main__":
    main()
