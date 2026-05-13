"""
Program Name: Unit_2_Lab

Author: Zachary Ostheimer

Purpose: This program asks a user  to input  bill amount then calculates suggested tips

Starter Code: No starter code was used

Date: 05/12/2026

"""

print("Restaurant Tip Calculator")
 
bill_total = float(input("Enter the total dinner bill: $"))
#get bill amount 
 
tip_15 = bill_total * 0.15
#calculate 15% tip
 
tip_20 = bill_total * 0.20
#calculate 20% tip
 
total_15 = bill_total + tip_15
#add 15% 
 
total_20 = bill_total + tip_20
#add 20% 
 
print()
print("--- Tip Suggestions ---")
print(f"Bill Total:          ${bill_total:.2f}")
print(f"15% Tip Suggestion:  ${tip_15:.2f}")
print(f"20% Tip Suggestion:  ${tip_20:.2f}")
 
print()
print("--- Total Bill with Tip ---")
print(f"Total with 15% Tip:  ${total_15:.2f}")
print(f"Total with 20% Tip:  ${total_20:.2f}")
 