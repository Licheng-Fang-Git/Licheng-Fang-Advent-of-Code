#include <iostream>
#include <fstream>
#include <string>

int part_one(std::istream& file){
    std::string line;
    int total = 0;
    while (std::getline(file, line)) {
        std::string input_num =  line;
        int num = std::stoi(input_num);
        num = (num/3) - 2;
        total += num;
    }
    return total;
}

int part_two(std::istream& file){
    std::cout << "hi" << "\n";
    std::string line;
    int total = 0;
    while (std::getline(file, line)) {
        int fuel_total = 0;
        std::string input_num =  line;
        int num = std::stoi(input_num);
        std::cout << num << "\n";
        while ((num/3) - 2 > 0){
            num = (num/3) - 2;
            std::cout << num << std::endl;
            fuel_total += num;
        }
        total += fuel_total;
    }
    return total;
}

int main() {
    std::ifstream file("../input.txt");

    // Always verify the file opened successfully
    if (!file.is_open()) {
        std::cerr << "Error: Could not open file.\n";
        return 1;
    }
    // std::cout << part_one(file) << std::endl;
    std::cout << part_two(file) << std::endl;

    return 0;
}
