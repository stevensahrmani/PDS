#Equipment Tracking & Sterilization -Unique items for contamination control
# Sterilized equipment sets
sterile_lab_equipment = {"Microscope", "Centrifuge", "Pipettes"}
sterile_er_equipment = {"Stethoscope", "Defibrillator", "Sutures"}

# Contaminated items
contaminated = {"Defibrillator", "Sutures", "Scalpel"}

# Sterilize ER equipment
sterile_er_equipment -= contaminated
print("Sterile ER Equipment:", sterile_er_equipment)  
# Output: {'Stethoscope'}

sterile_lab_equipment -= contaminated
print("Sterile Lab Equipment:", sterile_lab_equipment)  
# Output: {'Microscope', 'Centrifuge', 'Pipettes'}

# Combine all sterile tools
all_sterile = sterile_lab_equipment | sterile_er_equipment
print("All Sterile Equipment:", all_sterile)  
# Output: {'Microscope', 'Centrifuge', 'Pipettes', 'Stethoscope'}

# combine all contaminated tools
all_contaminated = contaminated | {"Scalpel"}
print("All Contaminated Equiment:", all_contaminated)  
# Output: {'Defibrillator', 'Sutures', 'Scalpel'}