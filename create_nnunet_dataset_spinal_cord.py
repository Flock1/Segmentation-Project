# import os
# import shutil
# from glob import glob
# import nibabel as nib
# import numpy as np

# # === CONFIGURATION ===
# source_folder = "/home/sarvagya-pc/Desktop/Balgrist_neuroimg/mesh_segmentation/test_set_niftis/data_for_opm_source_recon/" 
# target_base = "/home/sarvagya-pc/Desktop/nnUNet_old/nnUNet_raw/Dataset501_SpinePredictor"

# # Define which distinct string in your filenames identifies each organ
# # CHANGE THESE to match your actual filenames!
# organ_priority = [
#     ("skin_mask", 0),   # becomes _0000
#     ("rib_mask", 1),   # becomes _0001
#     ("sternum_mask", 2),   # becomes _0002
#     ("vertebrae_mask", 3),   # becomes _0003
#     ("heart_mask", 4), # becomes _0004
#     ("lung_mask", 5),   # becomes _0005
#     # ("spine_inside_canal", 6)  # The target (label)
# ]
# # =====================

# imagesTr = os.path.join(target_base, "imagesTr")
# labelsTr = os.path.join(target_base, "labelsTr")
# os.makedirs(imagesTr, exist_ok=True)
# os.makedirs(labelsTr, exist_ok=True)
# files = []
# # Get all files
# subject_ids = sorted(next(os.walk(source_folder))[1])
# patient_groups = {}

# for i, sub_id in enumerate(subject_ids):
#     print(sub_id)
#     # Construct path to this patient's files
#     # (Update this path logic to match your folder structure exactly)
#     patient_dir = os.path.join(source_folder, sub_id, "data_for_matlab/niftis_from_ct")
#     all_files = glob(os.path.join(patient_dir, "*.nii.gz"))
#     # print(all_files)
    
#     if not all_files:
#         print(f"Skipping {sub_id} (no files found)")
#         continue

#     # 1. Load one file to get the dimensions and affine (geometry)
#     reference_img = nib.load(all_files[0])
#     affine = reference_img.affine
#     header = reference_img.header
#     shape = reference_img.shape
    
#     # 2. Create an empty blank volume (filled with 0)
#     combined_volume = np.zeros(shape, dtype=np.uint8)
    
#     # 3. Layer the organs onto the volume
#     found_organs = []
#     for organ_name, value in organ_priority:
#         # Find the specific file for this organ
#         f_path = next((f for f in all_files if organ_name in os.path.basename(f)), None)
        
#         if f_path:
#             # Load data
#             organ_data = nib.load(f_path).get_fdata()
#             # Wherever this organ is 1, set the combined volume to its value
#             combined_volume[organ_data > 0] = value
#             found_organs.append(organ_name)
    
#     # 4. Find the Label (Spinal Cord)
#     cord_file = next((f for f in all_files if "spine_inside_canal" in os.path.basename(f)), None)
    
#     if cord_file and len(found_organs) > 0:
#         new_id = f"case_{i:03d}"
        
#         # Save Combined Input (Notice: _0000 only!)
#         input_nifti = nib.Nifti1Image(combined_volume, affine, header)
#         nib.save(input_nifti, os.path.join(imagesTr, f"{new_id}_0000.nii.gz"))
#         # print(os.path.join(imagesTr, f"{new_id}_0000.nii.gz"))
        
#         # Save Label (Copy the spinal cord file)
#         cord_img = nib.load(cord_file)
#         # Ensure label is 0 and 1
#         cord_data = cord_img.get_fdata()
#         cord_data[cord_data > 0] = 1 
#         label_nifti = nib.Nifti1Image(cord_data.astype(np.uint8), affine, header)
#         nib.save(label_nifti, os.path.join(labelsTr, f"{new_id}.nii.gz"))
#         # print(os.path.join(labelsTr, f"{new_id}.nii.gz"))
        
#         print(f"Saved {new_id}: Combined {found_organs}")
#     else:
#         print(f"Skipping {sub_id}: Missing spinal cord or inputs.")

# print("Done. All inputs are now single-channel combined maps.")

# for id in subject_ids:
#     # 2. Construct the specific path for THIS patient
#     # Note: Check if your path structure is exactly as written below
#     patient_path = os.path.join(source_folder, id, "data_for_matlab", "niftis_from_ct")
#     # print(patient_path)
    
#     # 3. Get all .nii.gz files just for THIS patient
#     current_patient_files = glob(os.path.join(patient_path, "*.nii.gz"))
#     # print(current_patient_files)
    
#     patient_groups[id] = {}
    
#     # 4. Loop through your 'identifiers' (skin, bone, etc.)
#     for organ_name, search_str in identifiers.items():
#         # Find the file in the list that matches the search string
#         found_file = next((f for f in current_patient_files if search_str in os.path.basename(f)), None)
        
#         if found_file:
#             patient_groups[id][organ_name] = found_file
#         else:
#             print(f"Warning: Could not find '{organ_name}' (string: {search_str}) for patient {id}")

# # Group by Patient ID (assuming ID is part before the first underscore)

# # for f in files:
# #     pat_id = f.split('_')[0]  # Adjust if your ID is different
# #     if pat_id not in patient_groups:
# #         patient_groups[pat_id] = {}
    
# #     # Check which organ this file is
# #     for key, search_str in identifiers.items():
# #         if search_str in f:
# #             patient_groups[pat_id][key] = f     
# print(patient_groups)
# # Copy and Rename
# case_count = 0
# for pat_id, organs in patient_groups.items():
#     # Check if we have all 5 required files (4 inputs + 1 target)
#     if len(organs) < 5:
#         print(f"Skipping {pat_id}: Missing some organ files. Found: {list(organs.keys())}")
#         continue

#     case_id = f"case_{case_count:03d}"
    
#     # 1. Move Inputs (Skin, Bone, Heart, Lung)
#     # Channel 0: Skin
#     shutil.copy(os.path.join(source_folder, organs['skin_mask']), 
#                 os.path.join(imagesTr, f"{case_id}_0000.nii.gz"))
    
#     # Channel 1: Bone
#     shutil.copy(os.path.join(source_folder, organs['rib_mask']), 
#                 os.path.join(imagesTr, f"{case_id}_0001.nii.gz"))
    
#     # Channel 2: Sternum
#     shutil.copy(os.path.join(source_folder, organs['sternum_mask']), 
#                 os.path.join(imagesTr, f"{case_id}_0002.nii.gz"))
    
#     # Channel 3: Vertebral Body
#     shutil.copy(os.path.join(source_folder, organs['vertebrae_mask']), 
#                 os.path.join(imagesTr, f"{case_id}_0003.nii.gz"))   

#     # Channel 4: Heart
#     shutil.copy(os.path.join(source_folder, organs['heart_mask']), 
#                 os.path.join(imagesTr, f"{case_id}_0004.nii.gz"))

#     # Channel 5: Lung
#     shutil.copy(os.path.join(source_folder, organs['lung_mask']), 
#                 os.path.join(imagesTr, f"{case_id}_0005.nii.gz"))

#     # 2. Move Target (Spinal Cord)
#     shutil.copy(os.path.join(source_folder, organs['spine_inside_canal']), 
#                 os.path.join(labelsTr, f"{case_id}.nii.gz"))
    
#     print(f"Processed {pat_id} -> {case_id}")
#     case_count += 1

# print(f"Done. {case_count} complete cases prepared.")


# import pandas as pd
# import numpy as np
# import nibabel as nib
# import os
# import glob

# def sanitize_header(img):
#     """
#     Forces the NIfTI header to be orthogonal (90-degree angles).
#     This fixes the 'ITK only supports orthonormal direction cosines' error.
#     """
#     qform = img.get_qform()
#     img.set_qform(qform)
#     sform = img.get_sform()
#     img.set_sform(sform)
    
#     # This is the magic line that snaps axes to orthogonal
#     return nib.as_closest_canonical(img)

# # === CONFIGURATION ===
# csv_path = "/media/sarvagya-pc/2TB HDD/backup_desktop/Balgrist_neuroimg/mesh_segmentation/spine_heart_ribs_meshes_and_voxels/train.csv"  # CSV with no header, just IDs
# source_root = "/home/sarvagya-pc/Desktop/totalsegmentor/Totalsegmentator_dataset_v201/" # Root folder containing patient subfolders
# target_base = "/home/sarvagya-pc/Desktop/nnUNet_old/nnUNet_raw/Dataset503_DetailedSpine"

# # Define the PRIORITY and MAPPING
# # "search_key": The string to look for in the filename
# # "value": The integer value to burn into the input volume
# # Order matters! Bottom items overwrite top items (Inner organs should be last)
# organ_map = [
#     # {"key": "skin",      "value": 1},
#     # {"key": "lung",      "value": 2}, # Catch lung_lower, lung_upper, etc.
#     # {"key": "heart",     "value": 3},
#     {"key": "rib",       "value": 1}, # Catch rib_left_1, rib_right_2, etc.
#     {"key": "vert",      "value": 2},  # Catch vertebrae_T1, vertebrae_L1, etc.
#     {"key": "sternum",   "value": 3}
# ]

# # Define what string identifies your LABEL (Spinal Cord)
# label_identifier = "spinal" 

# # =====================

# imagesTr = os.path.join(target_base, "imagesTr")
# labelsTr = os.path.join(target_base, "labelsTr")
# os.makedirs(imagesTr, exist_ok=True)
# os.makedirs(labelsTr, exist_ok=True)

# # 1. Read Subject IDs
# # header=None means first row is data, not labels
# df = pd.read_csv(csv_path, header=None)
# subject_ids = df[0].astype(str).tolist() # Convert first column to list of strings

# print(f"Found {len(subject_ids)} subjects in CSV.")

# for i, sub_id in enumerate(subject_ids):
#     print(f"Processing {sub_id} ({i+1}/{len(subject_ids)})")
#     # 2. Find the patient folder
#     # Adjust this path join to match your actual structure
#     # e.g. /data/Subject_001/ or /data/Subject_001/niftis/
#     patient_dir = os.path.join(source_root, sub_id)
    
#     # Recursive search for ALL .nii.gz files inside this patient's folder
#     # This helps if files are inside sub-sub-folders
#     patient_files = glob.glob(os.path.join(patient_dir, "**", "*.nii.gz"), recursive=True)
    
#     if not patient_files:
#         print(f"Skipping {sub_id}: No nifti files found in {patient_dir}")
#         continue

#     # 3. Initialize Volume using the first found file as reference
#     try:
#         raw_ref = nib.load(patient_files[0])
#         ref_img = sanitize_header(raw_ref)
#     except Exception as e:
#         print(f"Error loading reference for {sub_id}: {e}")
#         continue
        
#     affine = ref_img.affine
#     header = ref_img.header
#     # Create blank volume (zeros)
#     combined_vol = np.zeros(ref_img.shape, dtype=np.uint8)
    
#     # 4. Burn Organs into Volume
#     # We loop through our map (Skin -> Lung -> Heart -> Rib -> Vert)
#     found_any_organ = False
    
#     for item in organ_map:
#         key = item["key"]
#         val = item["value"]
        
#         # Find ALL files matching this key (e.g., all 24 rib files)
#         matching_files = [f for f in patient_files if key in os.path.basename(f).lower()]
        
#         for f_path in matching_files:
#             try:
#                 # Load the specific organ mask
#                 organ_data = nib.load(f_path).get_fdata()
                
#                 # Safety check: Ensure dimensions match
#                 if organ_data.shape != combined_vol.shape:
#                     print(f"Warning: Size mismatch for {os.path.basename(f_path)}. Skipping.")
#                     continue
                
#                 # Burn it in: Wherever organ is present (>0), set combined_vol to ID
#                 # This overwrites whatever was there before (Priority Logic)
#                 combined_vol[organ_data > 0.5] = val
#                 found_any_organ = True
                
#             except Exception as e:
#                 print(f"Failed to process {os.path.basename(f_path)}: {e}")

#     # 5. Handle the Label (Spinal Cord)
#     label_files = [f for f in patient_files if label_identifier in os.path.basename(f).lower()]
    
#     if not label_files:
#         print(f"Skipping {sub_id}: Spinal cord file missing.")
#         continue
    
#     # If multiple spinal files exist, take the first one, or merge them if needed
#     label_img = nib.load(label_files[0])
#     label_data = label_img.get_fdata()
#     # Ensure binary (0 and 1)
#     label_data = (label_data > 0.5).astype(np.uint8)

#     # 6. Save Final Files
#     if found_any_organ:
#         new_case_id = f"case_{i:03d}"
        
#         # Save Input (Combined Atlas)
#         # MUST end in _0000.nii.gz
#         out_img = nib.Nifti1Image(combined_vol, affine, header)
#         nib.save(out_img, os.path.join(imagesTr, f"{new_case_id}_0000.nii.gz"))
        
#         # Save Label (Spinal Cord)
#         out_lbl = nib.Nifti1Image(label_data, affine, header)
#         nib.save(out_lbl, os.path.join(labelsTr, f"{new_case_id}.nii.gz"))
        
#         print(f"Processed {sub_id} -> {new_case_id}")

# print("Dataset preparation complete.")


import nibabel as nib
import numpy as np
import os
import shutil

# === CONFIGURATION ===
# Path to your separate ground truth files
nnunet_folder = "/home/sarvagya-pc/Desktop/nnUNet_old/nnUNet_raw/Dataset504_GMSpine"
count = 0
nnunet_imagesTr_folder = f"{nnunet_folder}/imagesTr/"
if not os.path.exists(nnunet_imagesTr_folder):
    os.makedirs(nnunet_imagesTr_folder)
nnunet_labelsTr_folder = f"{nnunet_folder}/labelsTr/"
if not os.path.exists(nnunet_labelsTr_folder):
    os.makedirs(nnunet_labelsTr_folder)
for sub in subs_with_gm:

    foler = f"/media/sarvagya-pc/2TB HDD/Balgrist/GM_mask/new_data/{sub}/"
    for ses in os.listdir(foler):

        sub_folder = f"/media/sarvagya-pc/2TB HDD/Balgrist/GM_mask/new_data/{sub}/{ses}/anat/" 

        path_to_mri = f"{sub_folder}/{sub}_{ses}_acq-lumbarMEGRE3D_desc-crop_T2starw.nii"
        path_to_whole_cord = f"{sub_folder}/{sub}_{ses}_acq-lumbarMEGRE3D_desc-crop_space-orig_seg-manual_label-SC_mask.nii"
        path_to_gray_matter = f"{sub_folder}/{sub}_{ses}_acq-lumbarMEGRE3D_desc-crop_space-orig_seg-manualSB_label-GM_mask.nii"
        output_path_label = f"{nnunet_folder}/labelsTr/case_{count:03d}.nii.gz"
        output_path_mri = f"{nnunet_folder}/imagesTr/case_{count:03d}_0000.nii.gz"
        count += 1
        # Load Images
        cord_img = nib.load(path_to_whole_cord)
        gray_img = nib.load(path_to_gray_matter)

        cord_data = cord_img.get_fdata()
        gray_data = gray_img.get_fdata()

        # Create Empty Canvas
        final_label = np.zeros(cord_data.shape, dtype=np.uint8)

        # 1. Paint the Whole Cord as '1'
        # (Assuming your input cord mask is binary 1/0)
        final_label[cord_data > 0.5] = 1

        # 2. Paint the Gray Matter as '2' (Overwriting the cord)
        # This creates the mutually exclusive map: 
        # 1 = Cord only (White matter), 2 = Gray Matter
        final_label[gray_data > 0.5] = 2

        # Save
        new_img = nib.Nifti1Image(final_label, cord_img.affine, cord_img.header)
        nib.save(new_img, output_path_label)

        shutil.copy(path_to_mri, output_path_mri)

        print(f"Merged labels saved to {output_path_label}")
        print("Values present:", np.unique(final_label))
        print(f"mri {path_to_mri} copied to:", output_path_mri)
    # Should print: [0 1 2]