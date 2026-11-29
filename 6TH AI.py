# -*- coding: utf-8 -*-
"""
Created on Wed May 13 00:40:00 2026

@author: anamp
"""

print("Employee Performance Evaluation Expert System")

name = input("Enter Employee Name: ")

attendance = int(input("Enter Attendance Percentage: "))
task = int(input("Enter Task Completion Percentage: "))
communication = int(input("Enter Communication Skill Rating (1-10): "))

print("\nEvaluation Result")

if attendance >= 90 and task >= 90 and communication >= 8:
    performance = "Excellent"

elif attendance >= 75 and task >= 75 and communication >= 6:
    performance = "Good"

elif attendance >= 60 and task >= 60 and communication >= 5:
    performance = "Average"

else:
    performance = "Poor"

print("Employee Name:", name)
print("Performance:", performance)
