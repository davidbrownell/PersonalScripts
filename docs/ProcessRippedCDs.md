# Process Ripped CDs
Instructions on how to use `../Scripts/ProcessRippedCDs.py`.

## 1) Extract Content
Extract the `.wav` files.

### Windows
Use [Exact Audio Copy](https://www.exactaudiocopy.de/).

1) Get the CD metadata: `Database` -> `Get CD Information from` -> `Remote Metadata Provider` or `Alt + G`
2) Export CD Metadata: `Database` -> `Export CD Information To` -> `DB Text File`
3) Select all tracks
4) Extract the wav files: `Action` -> `Copy Selected Tracks` -> `Uncompressed` or `F5`
5) Copy the extracted db text file to the output directory
6) Ensure that the album art is saved
7) Ensure that the log file is saved

## 2) Run `ProcessRippedCDs.py`
Run `ProcessRippedCDs.py` to create `.flac` directory the archived content.

### Windows
Example if `.wav` files are extracted to `C:\Temp\Music\Source`:

`uv run ProcessRippedCDs.py C:\Temp\Music\Source C:\Temp\Music\Archive C:\Temp\Music\Flac`

## 3) Copy the `.flac` directory(s) to the server

### Windows
Copy the contents of `C:\Temp\Music\Flac` to the server.

## 4) Copy the archived content to S3

### Windows
Copy the contents of `C:\Temp\Music\Archive` to S3.

# Filenames
- Directories should be `<artist> - <year_released> - <album>`.
    - Filenames should be `<track_number> <song_title>`.
    - Album Art should be `<artist> - <album>.jpg`.
    - Log File should be `<artist> - <album>.log`.
    - DB Text File should be `<album>.txt`.
