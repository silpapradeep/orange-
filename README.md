# OrangeHRM POM Automation

This project automates the **Orange HRM Demo Website** using **Selenium + Python** with **Page Object Model (POM)**.

## Workflows Automated
- Login
- Navigate to PIM Module
- Add Employees
- Verify Employees in Employee List
- Logout

## Project Structure
```
pages/          -> Page Objects
tests/          -> Test Scripts
utils/          -> Driver Setup
```

## Setup & Run
```bash
# Install dependencies
pip install -r requirements.txt

# Run test
pytest tests/test_orangehrm.py -v
```

## Demo Video
[Loom Walkthrough Video](https://loom.com/share/your-video-link-here)
