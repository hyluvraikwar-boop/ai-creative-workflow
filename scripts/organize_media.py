from pathlib import Path
import argparse
import shutil

MEDIA_TYPES = {
    "Videos": [".mp4", ".mov", ".avi", ".mkv"],
    "Images": [".jpg", ".jpeg", ".png", ".webp"],
    "Audio": [".mp3", ".wav", ".aac"],
}

def organize_media(folder, apply_changes=False):
    folder = Path(folder).expanduser().resolve()

    if not folder.is_dir():
        print("Error: Folder does not exist.")
        return

    for category, extensions in MEDIA_TYPES.items():
        for file in folder.iterdir():
            if file.is_file() and file.suffix.lower() in extensions:
                destination = folder / category / file.name

                print(f"{file.name} -> {destination}")

                if apply_changes:
                    destination.parent.mkdir(
                        parents=True, exist_ok=True
                    )
                    shutil.move(str(file), str(destination))

    if not apply_changes:
        print("\nPreview only. Use --apply to organize files.")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(
        description="Organize video production media files."
    )
    parser.add_argument("folder", help="Media folder path")
    parser.add_argument(
        "--apply",
        action="store_true",
        help="Actually move files"
    )

    args = parser.parse_args()
    organize_media(args.folder, args.apply)
