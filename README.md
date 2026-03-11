# Smart File Organizer

A Python automation script that automatically organizes files into categorized folders based on file type.

This tool helps keep folders like **Downloads clean and structured** by sorting files into categories such as Images, PDFs, CSVs, Documents, and Others.

---

## Features

* Automatic file categorization
* Date-based folder organization
* Duplicate file detection
* Automatic backup creation
* Logging system to track file movements

---

## Technologies Used

* Python
* os module
* shutil module
* datetime module

---

## Project Structure

```
smart_file_organizer
│
├── organizer.py
├── organizer_log.txt
├── README.md
├── requirements.txt
└── screenshots
```

---

## Installation

Clone the repository

```
git clone https://github.com/poojashriram-1/smart_file_organizer.git
```

Navigate to the project directory

```
cd smart_file_organizer
```

---

## Usage

Run the script

```
python organizer.py
```

The script will:

1. Create a backup of the target folder
2. Scan all files
3. Move files into categorized folders

---

## Example Output

```
Moved photo.jpg → Images/2026-03
Moved report.pdf → PDFs/2026-03
Moved data.csv → CSVs/2026-03
```

---

## Screenshot

Add screenshots here to show the script output.

Example:

![Output Screenshot](before_organize.PNG)
![Output Screenshot](after_organize.PNG)
![Output Screenshot](logs.PNG)


---

## Future Improvements

* GUI interface
* Custom folder configuration
* Scheduled automatic organization
* Email notification after organization

---

## Author

Automation project built using Python for portfolio and freelance demonstrations.
