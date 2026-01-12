"""
1. Get image count in the final drive
"""

# import os
# import csv

# # Directory containing species folders
# base_dir = r"E:\\"  # Make sure this points to the folder with species subfolders
# output_dir = r"F:\\anub_scripts\\"

# # Prepare data for CSV
# data = []
# if os.path.exists(base_dir):
#     for species in os.listdir(base_dir):
#         species_path = os.path.join(base_dir, species)
#         if os.path.isdir(species_path):
#             image_count = len([f for f in os.listdir(species_path) if os.path.isfile(os.path.join(species_path, f))])
#             data.append([species, image_count])
# else:
#     print(f"Directory {base_dir} does not exist.")

# # CSV output path
# csv_path = os.path.join(output_dir, "species_image_counts.csv")
# with open(csv_path, mode='w', newline='') as file:
#     writer = csv.writer(file)
#     writer.writerow(["Species_name", "Image_count"])
#     writer.writerows(data)

# print(f"CSV file created at: {csv_path}")

"""
2. Generate Image count for all the images mined from Pl@ntNet
"""

# import os
# import csv

# # Path where Tynan's mined images live
# dump_dir = r"F:\Tynan's works\plant_net_scraper\dump"

# # Output CSV path
# output_dir = r"F:\anub_scripts"
# output_csv = os.path.join(output_dir, "tynan_image_count.csv")

# data = []

# for species in os.listdir(dump_dir):
#     species_path = os.path.join(dump_dir, species)
#     if os.path.isdir(species_path):
#         image_count = sum(
#             1 for f in os.listdir(species_path)
#             if os.path.isfile(os.path.join(species_path, f))
#         )
#         data.append([species, image_count])

# # Ensure output directory exists
# os.makedirs(output_dir, exist_ok=True)

# # Write CSV
# with open(output_csv, mode="w", newline="", encoding="utf-8") as f:
#     writer = csv.writer(f)
#     writer.writerow(["Species_name", "Image_count"])
#     writer.writerows(data)

# print(f"CSV generated at: {output_csv}")

"""
3. Generate expected image count from Pl@ntNet's archive.
"""

# import os
# import csv

# urls_dir = r"F:\Tynan's works\plant_net_scraper\species_urls"
# output_csv = r"F:\anub_scripts\tynan_expected_image_count.csv"
# log_file = r"F:\anub_scripts\encoding_ignored_lines.log"

# os.makedirs(os.path.dirname(output_csv), exist_ok=True)

# rows = []

# with open(log_file, "w", encoding="utf-8") as log:
#     for file in os.listdir(urls_dir):
#         if file.endswith(".txt"):
#             species_name = file.replace("_urls.txt", "").replace("_urls", "")
#             file_path = os.path.join(urls_dir, file)

#             urls = set()

#             # binary read → manual decode per line
#             with open(file_path, "rb") as f:
#                 for line_num, raw_line in enumerate(f, start=1):
#                     try:
#                         line = raw_line.decode("utf-8").strip()
#                         if line:
#                             urls.add(line)
#                     except UnicodeDecodeError:
#                         log.write(
#                             f"{file} | line {line_num} | raw_bytes={raw_line}\n"
#                         )

#             rows.append([species_name, len(urls)])

# with open(output_csv, "w", newline="", encoding="utf-8") as f:
#     writer = csv.writer(f)
#     writer.writerow(["Species_name", "Image_count"])
#     writer.writerows(rows)

# print(f"CSV generated at: {output_csv}")
# print(f"Corrupted lines logged at: {log_file}")

"""
4. General Clean Up
"""

# import csv
# import os

# input_csv  = r"F:\anub_scripts\tynan_expected_image_count.csv"
# output_csv = r"F:\anub_scripts\tynan_expected_image_count_cleaned.csv" # Output renamed to tynan_expected_image_count.csv

# if not os.path.exists(input_csv):
#     print(f"Input CSV not found: {input_csv}")
# else:
#     with open(input_csv, "r", encoding="utf-8") as infile, \
#          open(output_csv, "w", newline="", encoding="utf-8") as outfile:

#         reader = csv.reader(infile)
#         writer = csv.writer(outfile)

#         try:
#             header = next(reader)
#             writer.writerow(header)
#         except StopIteration:
#             print("Input CSV is empty. Nothing to clean.")
#         else:
#             for row in reader:
#                 if row and not row[0].startswith("._"):
#                     writer.writerow(row)

#     print(f"Cleaned CSV written to: {output_csv}")

"""
5. Images yet to mine
"""

# import os
# import csv

# # Paths
# dump_dir = r"F:\Tynan's works\plant_net_scraper\dump"
# urls_dir = r"F:\Tynan's works\plant_net_scraper\species_urls"
# output_csv = r"F:\anub_scripts\tynan_missing_urls.csv"
# os.makedirs(os.path.dirname(output_csv), exist_ok=True)

# rows = []

# for file in os.listdir(urls_dir):
#     if file.endswith(".txt") and not file.startswith("._"):
#         species_name = file.replace("_urls.txt", "").replace("_urls", "")
#         url_file_path = os.path.join(urls_dir, file)

#         # Get all mined images for this species
#         species_dump_path = os.path.join(dump_dir, species_name)
#         mined_images = set()
#         if os.path.isdir(species_dump_path):
#             for f in os.listdir(species_dump_path):
#                 if os.path.isfile(os.path.join(species_dump_path, f)):
#                     # remove extension, in case image has one
#                     mined_images.add(os.path.splitext(f)[0])

#         # Read URLs and check against mined images
#         with open(url_file_path, "r", encoding="utf-8", errors="ignore") as f:
#             for line in f:
#                 url = line.strip()
#                 if not url:
#                     continue
#                 image_id = url.split("/")[-1]  # last part of URL
#                 if image_id not in mined_images:
#                     rows.append([species_name, url])

# # Write CSV
# with open(output_csv, "w", newline="", encoding="utf-8") as f:
#     writer = csv.writer(f)
#     writer.writerow(["Species_name", "URL"])
#     writer.writerows(rows)

# print(f"CSV of missing URLs generated at: {output_csv}")

"""
6. Diff Tynan mined vs not mined (CSVs) (Output: Console)
"""

# import csv

# expected_csv = r"F:\anub_scripts\tynan_expected_image_count_cleaned.csv"
# mined_csv    = r"F:\anub_scripts\tynan_image_count.csv"

# # Load CSVs into dictionaries
# expected = {}
# with open(expected_csv, "r", encoding="utf-8") as f:
#     reader = csv.DictReader(f)
#     for row in reader:
#         expected[row["Species_name"]] = int(row["Image_count"])

# mined = {}
# with open(mined_csv, "r", encoding="utf-8") as f:
#     reader = csv.DictReader(f)
#     for row in reader:
#         mined[row["Species_name"]] = int(row["Image_count"])

# # Diff and print only species where counts differ
# print(f"{'Species_name':35} | Expected | Mined | Diff")
# print("-"*70)
# for species in expected:
#     exp_count = expected.get(species, 0)
#     mined_count = mined.get(species, 0)
#     diff = exp_count - mined_count
#     if diff != 0:
#         print(f"{species:35} | {exp_count:8} | {mined_count:5} | {diff:4}")

"""
7. Get image count total for all species (sum of final drive and Tynan's mined images)
"""

# import csv
# import os

# # INPUT CSVs
# final_dataset_csv = "species_image_counts.csv"
# tynan_mined_csv   = "tynan_image_count.csv"

# # OUTPUT CSV
# output_csv = "total_image_count_plantnet_and_drive.csv"

# # Load final dataset counts (authoritative list)
# final_counts = {}
# with open(final_dataset_csv, "r", encoding="utf-8") as f:
#     reader = csv.DictReader(f)
#     for row in reader:
#         final_counts[row["Species_name"]] = int(row["Image_count"])

# # Load Tynan mined counts
# tynan_counts = {}
# with open(tynan_mined_csv, "r", encoding="utf-8") as f:
#     reader = csv.DictReader(f)
#     for row in reader:
#         tynan_counts[row["Species_name"]] = int(row["Image_count"])

# rows = []
# below_400 = 0

# # Iterate over ALL species from final dataset
# for species, final_count in final_counts.items():
#     tynan_count = tynan_counts.get(species, 0)
#     total_images = final_count + tynan_count

#     rows.append([species, final_count, tynan_count, total_images])

#     if total_images < 400:
#         below_400 += 1

# # Write output CSV
# with open(output_csv, "w", newline="", encoding="utf-8") as f:
#     writer = csv.writer(f)
#     writer.writerow([
#         "Species_name",
#         "Final_drive_count",
#         "Tynan_mined_count",
#         "Total_image_count"
#     ])
#     writer.writerows(rows)

# print("=== WeedScan team status check ===")
# print(f"Total species: {len(final_counts)}")
# print(f"Species below 400 images: {below_400}")
# print(f"Output CSV written to: {os.path.abspath(output_csv)}")

"""
8. Get images below 400 count
"""

# import csv
# import os

# input_csv  = "total_image_count_plantnet_and_drive.csv"
# output_csv = "images_below_400.csv"

# rows = []

# with open(input_csv, "r", encoding="utf-8") as f:
#     reader = csv.DictReader(f)
#     for row in reader:
#         total_count = int(row["Total_image_count"])
#         if total_count < 400:
#             rows.append(row)

# with open(output_csv, "w", newline="", encoding="utf-8") as f:
#     writer = csv.DictWriter(
#         f,
#         fieldnames=[
#             "Species_name",
#             "Final_drive_count",
#             "Tynan_mined_count",
#             "Total_image_count"
#         ]
#     )
#     writer.writeheader()
#     writer.writerows(rows)

# print(f"Species below 400 images: {len(rows)}")
# print(f"CSV written to: {os.path.abspath(output_csv)}")


"""
9. Range of image counts, and corresponding species along with visualisation
"""

# import csv
# import os
# import matplotlib.pyplot as plt

# input_csv  = "images_below_400.csv"
# output_csv = "image_count_ranges.csv"

# # Buckets
# ranges = {
#     "1-100": 0,
#     "100-250": 0,
#     "250-350": 0,
#     "350+": 0
# }

# with open(input_csv, "r", encoding="utf-8") as f:
#     reader = csv.DictReader(f)
#     for row in reader:
#         count = int(row["Total_image_count"])
#         if 1 <= count < 100:
#             ranges["1-100"] += 1
#         elif 100 <= count < 250:
#             ranges["100-250"] += 1
#         elif 250 <= count < 350:
#             ranges["250-350"] += 1
#         else:
#             ranges["350+"] += 1

# # Write range CSV
# with open(output_csv, "w", newline="", encoding="utf-8") as f:
#     writer = csv.writer(f)
#     writer.writerow(["range", "species_count"])
#     for r, c in ranges.items():
#         writer.writerow([r, c])

# # Plot (matplotlib)
# plt.figure()
# plt.bar(ranges.keys(), ranges.values())
# plt.xlabel("Image Count Range")
# plt.ylabel("Number of Species")
# plt.title("Species Distribution (Images < 400)")
# plt.tight_layout()
# plt.show()

# print("Range CSV written to:", os.path.abspath(output_csv))
# print("Summary:", ranges)

"""
10. Get total image count for all species
"""

# import csv

# input_csv = "total_image_count_plantnet_and_drive.csv"

# total_images = 0

# with open(input_csv, "r", encoding="utf-8") as f:
#     reader = csv.DictReader(f)
#     for row in reader:
#         total_images += int(row["Total_image_count"])

# print(f"Total images across all species: {total_images}")

"""
11. Only copy species from source to destination if the image set for that species is not already available. 
"""

# import os
# import csv
# import shutil

# # PATHS
# source_dir = r"F:\\"
# dest_dir   = r"D:\MoreImageSet"
# csv_path   = r"D:\anub_scripts\destination_species_validation.csv"

# # Load species already owned (from CSV)
# existing_species = set()
# with open(csv_path, "r", encoding="utf-8") as f:
#     reader = csv.DictReader(f)
#     for row in reader:
#         existing_species.add(row["Species_name"])

# os.makedirs(dest_dir, exist_ok=True)

# copied = 0
# skipped = 0

# # Iterate through source species folders
# for species in os.listdir(source_dir):
#     species_path = os.path.join(source_dir, species)

#     if not os.path.isdir(species_path):
#         continue

#     # Skip if species already exists in CSV
#     if species in existing_species:
#         skipped += 1
#         continue

#     dest_path = os.path.join(dest_dir, species)

#     # Copy entire species folder
#     # shutil.copytree(species_path, dest_path)
#     copied += 1

# print("=== Copy summary ===")
# print(f"Copied species folders : {copied}")
# print(f"Skipped (already owned): {skipped}")
# print(f"Destination            : {dest_dir}")

"""
12. Get a validation check to verify (11)
"""
# import os
# import csv

# # PATHS
# dest_dir = r"F:\\"
# original_csv = r"D:\anub_scripts\species_image_counts.csv"
# output_csv = r"D:\anub_scripts\destination_species_validation.csv"

# # Load original species list
# original_species = set()
# with open(original_csv, "r", encoding="utf-8") as f:
#     reader = csv.DictReader(f)
#     for row in reader:
#         original_species.add(row["Species_name"])

# rows = []
# new_species = 0
# existing_species = 0

# # Scan destination directory
# for species in os.listdir(dest_dir):
#     species_path = os.path.join(dest_dir, species)

#     if not os.path.isdir(species_path):
#         continue

#     image_count = sum(
#         1 for f in os.listdir(species_path)
#         if os.path.isfile(os.path.join(species_path, f))
#     )

#     present = species in original_species
#     if present:
#         existing_species += 1
#     else:
#         new_species += 1

#     rows.append([
#         species,
#         image_count,
#         "YES" if present else "NO"
#     ])

# # Write validation CSV
# with open(output_csv, "w", newline="", encoding="utf-8") as f:
#     writer = csv.writer(f)
#     writer.writerow([
#         "Species_name",
#         "Image_count",
#         "Present_in_original_csv"
#     ])
#     writer.writerows(rows)

# print("=== Validation summary ===")
# print(f"Total species in destination : {existing_species + new_species}")
# print(f"Present in original CSV      : {existing_species}")
# print(f"New species (to be added)    : {new_species}")
# print(f"CSV written to               : {output_csv}")

"""
13. Remove weird folders:
"""
# import csv
# import os

# input_csv  = r"D:\anub_scripts\destination_species_validation.csv"
# output_csv = r"D:\anub_scripts\destination_species_validation_cleaned.csv"

# removed_rows = []
# kept_rows = []

# with open(input_csv, "r", encoding="utf-8") as f:
#     reader = csv.DictReader(f)
#     fieldnames = reader.fieldnames

#     for row in reader:
#         species = row["Species_name"]
#         if species.startswith(".") or species.startswith("$"):
#             removed_rows.append(species)
#         else:
#             kept_rows.append(row)

# # Write cleaned CSV
# with open(output_csv, "w", newline="", encoding="utf-8") as f:
#     writer = csv.DictWriter(f, fieldnames=fieldnames)
#     writer.writeheader()
#     writer.writerows(kept_rows)

# # Print removed species
# print("=== Removed species (invalid names) ===")
# for s in removed_rows:
#     print(s)

# print("\n=== Cleanup summary ===")
# print(f"Removed rows : {len(removed_rows)}")
# print(f"Kept rows    : {len(kept_rows)}")
# print(f"Clean CSV    : {os.path.abspath(output_csv)}")

"""
14. Get species with less than 10 images
"""
# import csv
# import os

# input_csv  = r"D:\anub_scripts\destination_species_validation.csv"
# output_csv = r"D:\anub_scripts\species_below_10_images.csv"

# fieldnames = [
#     "Species_name",
#     "Image_count",
#     "Present_in_original_csv"
# ]

# rows = []

# with open(input_csv, "r", encoding="utf-8") as f:
#     reader = csv.DictReader(f)
#     for row in reader:
#         if int(row["Image_count"]) < 10:
#             clean_row = {k: row[k] for k in fieldnames}
#             rows.append(clean_row)

# with open(output_csv, "w", newline="", encoding="utf-8") as f:
#     writer = csv.DictWriter(f, fieldnames=fieldnames)
#     writer.writeheader()
#     writer.writerows(rows)

# print(f"Species with <10 images : {len(rows)}")
# print(f"CSV written to          : {os.path.abspath(output_csv)}")

"""
15. Copy images:
"""

import os
import csv
import shutil

# PATHS
source_dir = r"F:\\"
dest_dir   = r"D:\MoreImageSet"
csv_path   = r"D:\anub_scripts\destination_species_validation.csv"

# Load species to copy (Present_in_original_csv = "NO")
species_to_copy = []
with open(csv_path, "r", encoding="utf-8") as f:
    reader = csv.DictReader(f)
    for row in reader:
        if row["Present_in_original_csv"].strip().upper() == "NO":
            species_to_copy.append(row["Species_name"])

print(f"Total species to copy: {len(species_to_copy)}")

os.makedirs(dest_dir, exist_ok=True)

copied = 0
skipped = 0

# Iterate through source species folders
for species in os.listdir(source_dir):
    species_path = os.path.join(source_dir, species)

    if not os.path.isdir(species_path):
        continue

    if species not in species_to_copy:
        skipped += 1
        continue

    dest_path = os.path.join(dest_dir, species)

    # Copy entire species folder
    shutil.copytree(species_path, dest_path)
    copied += 1
    print(f"Copied: {species}")

print("=== Copy summary ===")
print(f"Copied species folders : {copied}")
print(f"Skipped (not in CSV)   : {skipped}")
print(f"Destination            : {dest_dir}")
