import pandas as pd
import numpy as np

# 1. PRODUCTION DEMAND & CAPACITY DATA (Simulated Factory Data)
# Demand for the upcoming production cycle
demand_data = {
    'Product_Name': ['Product_A', 'Product_B', 'Product_C'],
    'Target_Demand_Units': [1200, 800, 1500],
    'Machine_Hours_Per_Unit': [0.5, 0.75, 0.4], # Time needed on the main assembly line
    'Material_X_Required_Per_Unit': [2, 3, 1]     # Main raw material needed per unit
}

df_plan = pd.DataFrame(demand_data)

# Available resources in the factory for this cycle
TOTAL_AVAILABLE_MACHINE_HOURS = 1800  # Maximum capacity of the assembly line
CURRENT_MATERIAL_X_STOCK = 4500       # Raw material inventory on hand

print("--- INITIAL PRODUCTION PLAN & TARGETS ---")
print(df_plan, "\n")

# =========================================================================
# 2. CAPACITY & RESOURCE REQUIREMENT PLANNING (CRP)
# =========================================================================

# Calculate total resources required to meet the target demand
df_plan['Total_Machine_Hours_Needed'] = df_plan['Target_Demand_Units'] * df_plan['Machine_Hours_Per_Unit']
df_plan['Total_Material_X_Needed'] = df_plan['Target_Demand_Units'] * df_plan['Material_X_Required_Per_Unit']

total_hours_needed = df_plan['Total_Machine_Hours_Needed'].sum()
total_material_needed = df_plan['Total_Material_X_Needed'].sum()

# =========================================================================
# 3. FEASIBILITY ANALYSIS & SHORTAGE DETECTION
# =========================================================================
print("--- FACTORY FEASIBILITY ANALYSIS ---")

# Check Machine Capacity Bottleneck
print(f"Total Machine Hours Needed: {total_hours_needed} Hours")
print(f"Total Available Machine Capacity: {TOTAL_AVAILABLE_MACHINE_HOURS} Hours")
if total_hours_needed > TOTAL_AVAILABLE_MACHINE_HOURS:
    hours_shortage = total_hours_needed - TOTAL_AVAILABLE_MACHINE_HOURS
    print(f"⚠️ CAPACITY WARNING: Machine bottleneck detected! Shortage of {hours_shortage} hours.")
else:
    print("✅ Capacity Check: Safe. Sufficient machine hours available.")

print("-" * 50)

# Check Material Availability
print(f"Total Material X Needed: {total_material_needed} Units")
print(f"Current Material X Stock: {CURRENT_MATERIAL_X_STOCK} Units")
if total_material_needed > CURRENT_MATERIAL_X_STOCK:
    material_shortage = total_material_needed - CURRENT_MATERIAL_X_STOCK
    print(f"⚠️ MATERIAL SHORTAGE: Missing {material_shortage} units of Material X! Schedule an urgent PO.")
else:
    print("✅ Material Check: Safe. Inventory is sufficient for production.")
