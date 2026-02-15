#!/usr/bin/env python3
"""
Quick test for 5-module generation
"""

import sys
import os
sys.path.append('backend')

from app import extract_modules_from_content, generate_strict_5_module_questions

# Test syllabus with clear 5 modules
test_content = """
Module 1: Introduction to Programming
Basic programming concepts, variables, data types, operators, control structures.

Module 2: Data Structures and Algorithms  
Arrays, linked lists, stacks, queues, trees, sorting and searching algorithms.

Module 3: Object-Oriented Programming
Classes, objects, inheritance, polymorphism, encapsulation, abstraction principles.

Module 4: Database Management Systems
Relational databases, SQL queries, normalization, ACID properties, transactions.

Module 5: Software Engineering
SDLC models, testing strategies, version control, project management, documentation.
"""

def test_strict_5_modules():
    print("🧪 TESTING STRICT 5-MODULE GENERATION")
    print("=" * 60)
    
    # Extract modules
    modules = extract_modules_from_content(test_content)
    print(f"📋 Modules extracted: {len(modules)}")
    
    for module in modules:
        print(f"   • Module {module['number']}: {module['title']}")
    
    print("\n" + "=" * 60)
    print("🚀 GENERATING QUESTIONS FOR ALL 5 MODULES")
    print("=" * 60)
    
    # Generate questions
    questions = generate_strict_5_module_questions(
        modules, 
        10, 
        'mixed', 
        'CS101', 
        'Computer Science Fundamentals'
    )
    
    print(questions)
    
    # Verify all 5 modules are present
    module_count = 0
    for i in range(1, 6):
        if f"Module-{i}" in questions:
            module_count += 1
            print(f"✅ Module-{i} found in questions")
        else:
            print(f"❌ Module-{i} MISSING from questions")
    
    print(f"\n📊 RESULT: {module_count}/5 modules included")
    
    if module_count == 5:
        print("🎉 SUCCESS! All 5 modules have questions!")
    else:
        print("⚠️ WARNING: Not all modules covered!")

if __name__ == "__main__":
    test_strict_5_modules()