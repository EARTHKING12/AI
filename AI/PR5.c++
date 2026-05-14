#include<iostream>
#include<vector>

using namespace std;

class User {

public:

    string name;
    string password;
};

class Hospital {

public:

    vector<User> users;

    User u;

    // Register
    void registerUser() {

        cout << "Enter name to register: ";
        cin >> u.name;

        cout << "Enter password: ";
        cin >> u.password;

        for(int i=0; i<users.size(); i++) {

            if(users[i].name == u.name &&
               users[i].password == u.password) {

                cout << "User already exists\n";
                return;
            }
        }

        users.push_back(u);

        cout << "Registered Successfully\n";
    }

    // Login
    bool login() {

        string name, password;

        cout << "Enter name: ";
        cin >> name;

        cout << "Enter password: ";
        cin >> password;

        for(int i=0; i<users.size(); i++) {

            if(users[i].name == name &&
               users[i].password == password) {

                return true;
            }
        }

        return false;
    }

    // Patient Information
    void patientInfo() {

        cout << "\n----- Patient Information -----\n";

        cout << "Patient Name : " << u.name << endl;
        cout << "Disease      : Fever" << endl;
        cout << "Doctor       : Rahul Prasad" << endl;
        cout << "Status       : Critical" << endl;
    }

    // Facilities
    void facility() {

        cout << "\n----- Hospital Facilities -----\n";

        cout << "1. MRI\n";
        cout << "2. X-Ray\n";
        cout << "3. MBBS Doctors\n";
        cout << "4. Lift\n";
    }

    // Disease Recognition
    void diseaseRecognition() {

        cout << "\nDisease Detected : Fever\n";
        cout << "Suggested Medicine : Paracetamol\n";
    }

    // User Menu
    void userMenu() {

        int choice;

        do {

            cout << "\n----- User Menu -----\n";

            cout << "1. Patient Information\n";
            cout << "2. Facilities\n";
            cout << "3. Disease Recognition\n";
            cout << "4. Logout\n";

            cout << "Enter choice: ";
            cin >> choice;

            switch(choice) {

                case 1:
                    patientInfo();
                    break;

                case 2:
                    facility();
                    break;

                case 3:
                    diseaseRecognition();
                    break;

                case 4:
                    cout << "Logout Successful\n";
                    break;

                default:
                    cout << "Invalid Choice\n";
            }

        } while(choice != 4);
    }
};

int main() {

    Hospital h;

    int choice;

    do {

        cout << "\n----- Hospital Management System -----\n";

        cout << "1. Register\n";
        cout << "2. Login\n";
        cout << "3. Exit\n";

        cout << "Enter choice: ";
        cin >> choice;

        switch(choice) {

            case 1:
                h.registerUser();
                break;

            case 2:

                if(h.login()) {

                    cout << "Login Successful\n";

                    h.userMenu();
                }

                else {

                    cout << "Login Failed\n";
                }

                break;

            case 3:
                cout << "Thank You\n";
                break;

            default:
                cout << "Invalid Choice\n";
        }

    } while(choice != 3);

    return 0;
}