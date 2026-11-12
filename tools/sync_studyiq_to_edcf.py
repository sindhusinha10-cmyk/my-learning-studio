import os
import shutil
import subprocess

def main():
    src_crux = os.path.abspath("economy/studyiq upsc economics crux")
    dst_crux = os.path.abspath("scratch/edcf_worktree/economy/studyiq upsc economics crux")
    
    src_report = os.path.abspath("economy/audit/AUDITOR2-STUDYIQ-UPSC-CRUX-FORENSIC-GAP-REPORT.md")
    dst_report = os.path.abspath("scratch/edcf_worktree/economy/audit/AUDITOR2-STUDYIQ-UPSC-CRUX-FORENSIC-GAP-REPORT.md")
    
    if not os.path.exists("scratch/edcf_worktree"):
        print("edcf_worktree does not exist yet.")
        return
        
    print("Copying StudyIQ PDFs to edcf worktree...")
    if os.path.exists(dst_crux):
        shutil.rmtree(dst_crux)
    shutil.copytree(src_crux, dst_crux)
    print("StudyIQ PDFs copied.")
    
    print("Copying Forensic Gap Report to edcf worktree...")
    os.makedirs(os.path.dirname(dst_report), exist_ok=True)
    shutil.copy2(src_report, dst_report)
    print("Forensic Gap Report copied.")
    
    cwd = os.path.abspath("scratch/edcf_worktree")
    print("Running git status in edcf worktree...")
    res = subprocess.run(["git", "status", "-s"], cwd=cwd, capture_output=True, text=True)
    print(res.stdout[:500])
    
    print("Adding files to git in edcf worktree...")
    subprocess.run(["git", "add", "economy/studyiq upsc economics crux", "economy/audit/AUDITOR2-STUDYIQ-UPSC-CRUX-FORENSIC-GAP-REPORT.md"], cwd=cwd, check=True)
    
    commit_msg = "docs(economy): import StudyIQ UPSC Economics Crux PDFs and 1861-line forensic gap report for Auditor 2"
    res_commit = subprocess.run(["git", "commit", "-m", commit_msg], cwd=cwd, capture_output=True, text=True)
    print(res_commit.stdout)
    
    print("Pushing to origin/arena/edcf8c4f-mp...")
    res_push = subprocess.run(["git", "push", "origin", "arena/edcf8c4f-mp"], cwd=cwd, capture_output=True, text=True)
    print(res_push.stdout)
    print(res_push.stderr)
    print("Sync to Auditor 2 branch complete.")

if __name__ == "__main__":
    main()

