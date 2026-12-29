import csv, shutil, sys

SRC = '/home/riz/Downloads/kerala_auto_parts_app_files/kerala_auto_parts_master_v3.csv'
DST = '/home/riz/Downloads/kerala_auto_parts_app_files/kerala_auto_parts_master_v3_edited.csv'

# Build backup first
shutil.copy2(SRC, SRC + '.bak')

removed = 0
replaced_motorised = 0
replaced_manual = 0
kept = 0

with open(SRC, newline='') as fin, open(DST, 'w', newline='') as fout:
    reader = csv.reader(fin)
    writer = csv.writer(fout)
    header = next(reader)
    writer.writerow(header)
    for row in reader:
        # col 12 = part_spec_type (1-indexed col 13)
        spec = row[12]
        if spec == 'Manual Lever / Early Motorised (No Indicator)':
            removed += 1
            continue  # drop row entirely
        if spec == 'Motorised Adjusting (With / Without Indicator)':
            row[12] = 'Motorised Adjusting ( Without Indicator)'
            replaced_motorised += 1
        elif spec == 'Base / Manual Lever Adjusting Type':
            row[12] = 'Manual Lever Adjusting Type'
            replaced_manual += 1
        kept += 1
        writer.writerow(row)

print(f"Removed rows: {removed}")
print(f"Replaced motorised: {replaced_motorised}")
print(f"Replaced manual lever: {replaced_manual}")
print(f"Kept rows: {kept}")
print(f"Output written to: {DST}")
print(f"Backup at: {SRC}.bak")
