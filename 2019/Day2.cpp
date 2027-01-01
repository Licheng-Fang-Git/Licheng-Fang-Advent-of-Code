#include <iostream>
#include <fstream>
#include <string>
#include <vector>

int part_one(std::istream& file){
    std::string line;
    std::vector<int> program = {};
    while (std::getline(file, line)) {
        std::string input = line;
        std::string digit = "";
        for (char p : input){
            if (p == ','){
                program.push_back(std::stoi(digit));
                digit = "";
            }
            else{
                digit += p;
            }
        }
        program.push_back(std::stoi(digit));
        for (int i = 0; i < program.size(); i++){
            if (program[i] == 1){
                int val1 = program[program[i + 1]];
                int val2 = program[program[i + 2]];
                int adding_nums = val1 + val2;
                program[program[i + 3]] = adding_nums;
                i += 3;
            }
            else if(program[i] == 2){
                int val1 = program[program[i + 1]];
                int val2 = program[program[i + 2]];
                int mul_nums = val1 * val2;
                program[program[i + 3]] = mul_nums;
                i += 3;
            }
            else if(program[i] == 99){
                i = program.size();
            }
        }

    }
    return program[0];

}

int part_two(std::istream& file){
    std::string line;
    std::vector<int> program = {};
    while (std::getline(file, line)) {
        std::string input = line;
        std::string digit = "";
        for (char p : input){
            if (p == ','){
                program.push_back(std::stoi(digit));
                digit = "";
            }
            else{
                digit += p;
            }
        }
        program.push_back(std::stoi(digit));
        for (int i = 0; i < program.size(); i++){
            if (program[i] == 1){
                int val1 = program[program[i + 1]];
                int val2 = program[program[i + 2]];
                int adding_nums = val1 + val2;
                program[program[i + 3]] = adding_nums;
                i += 3;
            }
            else if(program[i] == 2){
                int val1 = program[program[i + 1]];
                int val2 = program[program[i + 2]];
                int mul_nums = val1 * val2;
                program[program[i + 3]] = mul_nums;
                i += 3;
            }
            else if(program[i] == 99){
                i = program.size();
            }
        }

    }
    return program[0];
}

int main() {
    std::ifstream file("../input.txt");

    // Always verify the file opened successfully
    if (!file.is_open()) {
        std::cerr << "Error: Could not open file.\n";
        return 1;
    }
    std::cout << part_one(file) << std::endl;
    // std::cout << part_two(file) << std::endl;

    return 0;
}