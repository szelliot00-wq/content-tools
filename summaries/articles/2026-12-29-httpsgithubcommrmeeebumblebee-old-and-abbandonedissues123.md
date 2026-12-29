# rm -rf /usr (2011)

Source: https://github.com/MrMEEE/bumblebee-Old-and-abbandoned/issues/123

## Summary
This is a GitHub issue (#123) filed in May 2011 against the Bumblebee Linux graphics driver project. A single extra space in the install script turned `rm -rf /usr/lib/nvidia-current/xorg/xorg` into `rm -rf /usr /lib/nvidia-current/xorg/xorg`, causing the script to wipe the entire `/usr` directory on Ubuntu systems. The maintainer (MrMEEE) acknowledged the bug the same day and pushed a fix, but not before multiple users had their systems destroyed and had to reinstall Linux. The issue became something of an internet legend, still drawing comments 14 years later.

## Key takeaways
- A single accidental space in a shell script path caused `rm -rf /usr` — a catastrophic, unrecoverable deletion of a core system directory.
- At least two users confirmed their systems were destroyed and required a full Linux reinstall before the fix landed.
- The maintainer fixed it the same day with a commit titled "GIANT BUG... causing /usr to be deleted... so sorry...."
- Shell scripts that run destructive commands (`rm -rf`) should validate paths before executing, ideally refusing to run if a path resolves to a system-critical directory.
- The bug illustrates why install scripts should be tested in isolated environments (VMs, containers) before being distributed — especially those that run as root.
- Despite the damage, the original reporter ended up forgiving the maintainer, praising the driver as "legendary" work that saved them from using Windows.