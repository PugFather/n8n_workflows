#!/usr/bin/env python3
"""
n8n Workflow Organization Script
Organizes 2053+ n8n workflows into meaningful subfolders based on functionality
"""

import os
import shutil
import re
from pathlib import Path

def get_workflow_files(directory):
    """Get all JSON workflow files from the directory"""
    return [f for f in os.listdir(directory) if f.endswith('.json')]

def categorize_workflow(filename):
    """Categorize workflow based on filename patterns"""
    filename_lower = filename.lower()
    
    # AI & LLM Workflows
    ai_patterns = [
        'ai', 'gpt', 'openai', 'deepseek', 'claude', 'gemini', 'llm', 'agent', 
        'chatbot', 'chat model', 'langchain', 'ollama', 'anthropic'
    ]
    if any(pattern in filename_lower for pattern in ai_patterns):
        return 'AI_and_LLM_Workflows'
    
    # Video & Media Automation
    video_patterns = [
        'youtube', 'tiktok', 'video', 'image', 'flux', 'kling', 'media', 
        'instagram', 'reels', 'shorts', 'transcript'
    ]
    if any(pattern in filename_lower for pattern in video_patterns):
        return 'Video_and_Media_Automation'
    
    # Social Media & Marketing
    social_patterns = [
        'social media', 'facebook', 'twitter', 'linkedin', 'pinterest', 
        'discord', 'marketing', 'content creator', 'caption', 'post'
    ]
    if any(pattern in filename_lower for pattern in social_patterns):
        return 'Social_Media_and_Marketing'
    
    # Communication & Messaging
    comm_patterns = [
        'telegram', 'whatsapp', 'sms', 'email', 'gmail', 'message', 
        'chat', 'line', 'messenger'
    ]
    if any(pattern in filename_lower for pattern in comm_patterns):
        return 'Communication_and_Messaging'
    
    # Google Services Integration
    google_patterns = [
        'google', 'sheets', 'drive', 'calendar', 'gmail', 'docs'
    ]
    if any(pattern in filename_lower for pattern in google_patterns):
        return 'Google_Services_Integration'
    
    # Database & CRM
    db_patterns = [
        'airtable', 'database', 'postgres', 'mysql', 'supabase', 'notion', 
        'crm', 'pipedrive', 'hubspot', 'salesforce'
    ]
    if any(pattern in filename_lower for pattern in db_patterns):
        return 'Database_and_CRM'
    
    # E-commerce & Business
    ecommerce_patterns = [
        'shopify', 'stripe', 'woocommerce', 'commerce', 'payment', 'order', 
        'invoice', 'billing', 'product'
    ]
    if any(pattern in filename_lower for pattern in ecommerce_patterns):
        return 'Ecommerce_and_Business'
    
    # Web & API Integration
    web_patterns = [
        'webhook', 'api', 'http', 'rest', 'scraping', 'scraper', 'web', 
        'url', 'endpoint'
    ]
    if any(pattern in filename_lower for pattern in web_patterns):
        return 'Web_and_API_Integration'
    
    # Productivity & Tools
    productivity_patterns = [
        'form', 'todo', 'task', 'schedule', 'reminder', 'calendar', 
        'meeting', 'zoom', 'productivity', 'automation'
    ]
    if any(pattern in filename_lower for pattern in productivity_patterns):
        return 'Productivity_and_Tools'
    
    # Analytics & Reporting
    analytics_patterns = [
        'analytics', 'report', 'dashboard', 'metrics', 'tracking', 
        'monitor', 'alert', 'log'
    ]
    if any(pattern in filename_lower for pattern in analytics_patterns):
        return 'Analytics_and_Reporting'
    
    # File & Document Management
    file_patterns = [
        'file', 'document', 'pdf', 'csv', 'excel', 'upload', 'download', 
        'storage', 'backup'
    ]
    if any(pattern in filename_lower for pattern in file_patterns):
        return 'File_and_Document_Management'
    
    # Numbered and General Workflows
    if re.match(r'^\d+_', filename) or filename.startswith('workflow_'):
        return 'Numbered_and_General_Workflows'
    
    # Miscellaneous (catch-all)
    return 'Miscellaneous_Workflows'

def create_folders_and_move_files(source_dir, target_base_dir):
    """Create category folders and move workflow files"""
    
    if not os.path.exists(source_dir):
        print(f"Error: Source directory {source_dir} does not exist")
        return
    
    # Create target base directory if it doesn't exist
    os.makedirs(target_base_dir, exist_ok=True)
    
    # Get all workflow files
    workflow_files = get_workflow_files(source_dir)
    print(f"Found {len(workflow_files)} workflow files")
    
    # Categorize files
    categories = {}
    for filename in workflow_files:
        category = categorize_workflow(filename)
        if category not in categories:
            categories[category] = []
        categories[category].append(filename)
    
    # Print categorization summary
    print("\nCategorization Summary:")
    print("=" * 50)
    total_files = 0
    for category, files in sorted(categories.items()):
        print(f"{category}: {len(files)} files")
        total_files += len(files)
    print(f"\nTotal: {total_files} files")
    
    # Create folders and move files
    print("\nCreating folders and moving files...")
    print("=" * 50)
    
    for category, files in categories.items():
        # Create category folder
        category_path = os.path.join(target_base_dir, category)
        os.makedirs(category_path, exist_ok=True)
        
        # Move files to category folder
        moved_count = 0
        for filename in files:
            source_path = os.path.join(source_dir, filename)
            target_path = os.path.join(category_path, filename)
            
            try:
                shutil.move(source_path, target_path)
                moved_count += 1
            except Exception as e:
                print(f"Error moving {filename}: {e}")
        
        print(f"✓ {category}: {moved_count}/{len(files)} files moved")
    
    print("\nOrganization complete!")

def main():
    """Main function to organize workflows"""
    
    # Configuration
    source_directory = "./workflows"  # Current workflows directory
    target_directory = "./organized_workflows"  # New organized structure
    
    print("n8n Workflow Organization Script")
    print("=" * 50)
    print(f"Source: {source_directory}")
    print(f"Target: {target_directory}")
    print()
    
    # Confirm before proceeding
    confirm = input("This will move all workflow files to new folders. Continue? (y/N): ")
    if confirm.lower() != 'y':
        print("Operation cancelled.")
        return
    
    # Organize workflows
    create_folders_and_move_files(source_directory, target_directory)
    
    print(f"\n✓ All workflows have been organized in: {target_directory}")

if __name__ == "__main__":
    main()
