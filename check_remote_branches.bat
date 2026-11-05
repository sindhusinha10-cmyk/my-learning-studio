@echo off
cd /d "f:\Code by Akshat\mppsc"
git ls-remote --heads origin > remote_branches.txt
type remote_branches.txt
