# Python Essentials Lab Assignments

Course: Python Essentials (23CSE1012)

A collection of ten introductory Python lab exercises based on the course lab manual. Each script can be executed independently.

| Assignment | Topic | CO |
| --- | --- | --- |
| [01](assignment_01_calculator.py) | Calculator and exception handling | CO1 |
| [02](assignment_02_gravity.py) | Earth and Moon gravity | CO1 |
| [03](assignment_03_list_management.py) | Assignment list management | CO2 |
| [04](assignment_04_substring.py) | Substring searching and equality | CO2 |
| [05](assignment_05_class_average.py) | Student and class average | CO3 |
| [06](assignment_06_password_checker.py) | Password validation (dummy inputs only) | CO3 |
| [07](assignment_07_function_calculation.py) | Function parameters and weighted sum | CO4 |
| [08](assignment_08_shape_area.py) | Area calculation using conditional dispatch | CO4 |
| [09](assignment_09_file_handling.py) | Read a text file | CO5 |
| [10](assignment_10_matplotlib.py) | Line, scatter, box, bar and pie plots | CO5 |

## Run locally

Python 3 is required. Open this folder in VS Code or a terminal.

```bash
python3 -m venv .venv
source .venv/bin/activate
python3 -m pip install -r requirements.txt
python3 assignment_01_calculator.py
```

Replace the last filename with any assignment file. Assignment 9 uses the included `data.txt`. Assignment 10 requires Matplotlib and a graphical environment to display the plots.

## Implementation notes

- Assignment 2 is a reconstructed example because the separate original gravity challenge source was not supplied. The `layout` variable is defined here as a string; the original may differ.
- Assignment 7 uses fixed fictional sample values to demonstrate the function rather than collecting personal dietary input.
- Assignment 8 uses a shape selector and default argument rather than traditional signature-based overloading.
- Scripts are practice implementations based on the manual, not official instructor-provided solutions. Review and understand them before submission.
