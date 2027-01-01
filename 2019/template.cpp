#include <iostream>
#include <fstream>
#include <string>

int part_one(std::istream& file){
    std::string line;
    while (std::getline(file, line)) {
        std::string input =  line;
    }
    return 0;
}

int part_two(std::istream& file){
    std::string line;
    while (std::getline(file, line)) {
        std::string input =  line;
    }
    return 0;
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
