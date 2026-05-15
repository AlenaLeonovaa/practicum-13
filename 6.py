for hod in range(100, 334):
  mat = hod * 3
  
  if len(set(str(mat)) | set(str(hod))) == 6:
    print(f"{hod}+{hod}+{hod}={mat}")
    