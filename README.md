The Python Diner is a food ordering simulator with an interface that allows the user to add certain items to their order, choose a tip, and pay a total in the end.

The problem that I was trying to solve was that it is hard for everyday users to navigate and simulate custom orders to figure out approximate budgets and this project's aim was to solve that using visuals and an interface

Note: My original plan was entirely different

The MVP backend (order_machine.py):
This acts as the foundational engine for the food ordering system. It manages all core business logic independently of the graphical user interface and can work on its own with just printing out text
Menu & Data Structures: Defines the dictionary of menu items, complete with item numbers, names, prices, and categories (Mains, Sides, Drinks, Desserts).
Financial Calculations: Handles precise computations and strives for displaying in the right format with right decimal counts.
Order Persistence: Automatically appends and saves completed customer orders and total costs to an orders.txt transaction log.

[ User / GUI (food_gui.py) ] 
       │
       ├── Browse Menu & View Images (.jpeg/.png via background conversion)
       ├── Adjust Quantities & Manage Cart
       │
       ▼
[ Backend Engine (order_machine.py) ]
       │
       ├── Calculate Subtotals, Tax, & Tips
       └── Save Completed Order ──► [ orders.txt ]

Step by step Instructions:

This project is built to run natively in Python 3 with zero third-party package dependencies (no manual installation of Pillow or external libraries required). It features an automated background image-processing pipeline that converts .jpeg files for Tkinter compatibility natively on macOS.

Step-by-Step Instructions
Clone the Repository
Open your terminal and clone the project from GitHub:
Bash
git clone https://github.com/DigitalArch1/food_order_project.git
Navigate to the Project Directory
Bash
cd food_order_project
Verify Project Files & Structure
Ensure your project folder contains the following core files and the images/ directory:
food_gui.py (Frontend graphical interface)
order_machine.py (Backend logic and pricing engine)
images/ (Folder containing menu item .jpeg images)
Run the Application
Launch the graphical interface directly from your terminal:
Bash
python3 food_gui.py

Prerequisites:
- VS code
- Python 3
- Tkinter module/package
- SubProcess module/package
- Some terminal

Example Usage, Input, and Output
Example Scenario
Browsing: The application opens displaying Python Diner. The user clicks the "Mains" category filter button to narrow down the menu.
Input:
The user navigates to item 1. Burger and uses the quantity spinbox to select a quantity of 2.
The user clicks "Add to Cart".
In the checkout panel, the user enters the customer name Alice and sets the tip percentage to 15.
The user clicks "Complete Checkout".
Output:
A confirmation pop-up dialog appears:
Plaintext
Thank you, Alice!
Subtotal: $19.98
Tax (8%): $1.60
Tip (15%): $3.00
TOTAL: $24.58


[x] Core Architecture Setup: Created a clean dual-file design separating backend logic (order_machine.py) from the frontend UI (food_gui.py).
[x] Backend & Logging: Implemented automated subtotal computation, tax scaling, currency formatting, and transaction logging to orders.txt.
[x] Native Image Pipeline: W an automated background converter using tkinter
[x] Advanced GUI Features: Added category quick-filters (Mains, Sides, Drinks, Desserts), quantity selectors, and item navigation counters (Item X of Y).
[x] Git Version Control & Sync: Reconciled remote repository conflicts and successfully structured version control commits for all advanced features.
