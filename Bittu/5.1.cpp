// # Simple Customer Support Chatbot
// # 5.    Develop an elementary chatbot for any suitable customer interaction application.
#include <iostream>
using namespace std;

// Global variable
string name;

// Function to display welcome message
void welcome() {
    cout << "****** Welcome to Food Shop ******" << endl;
    cout << "" << endl << endl;
}

// Function to get user info
void info() {
    cout << "Can I know your good name: ";
    cin >> name;
    cout << "Hey " << name << "! Good to see you here!!!" << endl;
    cout << "I will help you to book your dish and drinks" << endl << endl;
}

// Function to display menu
void menu() {
    cout << "\n------ MENU ------\n";
    cout << "1. Pizza       Rs.200\n";
    cout << "2. Mango Juice Rs.70\n";
    cout << "3. Apple Juice Rs.80\n";
    cout << "4. Exit\n";
}

// Function to place order
void order(int choice) {
    int price = 0;
    string product;

    // Assign product and price
    switch(choice) {
        case 1:
            product = "Pizza";
            price = 200;
            break;
        case 2:
            product = "Mango Juice";
            price = 70;
            break;
        case 3:
            product = "Apple Juice";
            price = 80;
            break;
        default:
            return;
    }

    int quantity;
    cout << "\nEnter quantity: ";
    cin >> quantity;

    int total = price * quantity;

    cout << "\nThank you for choosing " << product << endl;

    string mobile, address;
    cout << "Enter your mobile number: ";
    cin >> mobile;

    cout << "Enter your delivery address: ";
    cin.ignore();
    getline(cin, address);

    cout << "\nChoose payment mode:\n1. Online\n2. Cash on Delivery\n";
    int pay;
    cin >> pay;

    string paymode;
    if(pay == 1){
        paymode="Online";
    }
    else{
        paymode="Cash on Delivey";
    }

    // Bill summary
    cout << "\n******** ORDER DETAILS ********\n";
    cout << "Customer Name: " << name << endl;
    cout << "Product: " << product << endl;
    cout << "Quantity: " << quantity << endl;
    cout << "Total Price: Rs." << total << endl;
    cout << "Mobile: " << mobile << endl;
    cout << "Address: " << address << endl;
    cout << "Payment Mode: " << paymode << endl;
    cout << "*******************************\n";
}

int main() {
    welcome();
    info();

    int choice;

    while(true) {
        menu();
        cout << "\nEnter your choice: ";
        cin >> choice;

        if(choice == 4) {
            cout << "\nThank you for visiting! " << endl;
            break;
        }

        if(choice >= 1 && choice <= 3) {
            order(choice);
        } else {
            cout << "Invalid choice! Try again.\n";
        }
    }

    return 0;
}