#include <iostream>
#include <fstream>
#include <string>
#include <unordered_set>
#include <vector>
#include <set>
using namespace std;

int part_one(std::istream& file){
    std::string line;
    std::vector<std::string> instructions;
    std::set<std::pair<int,int>> coordinates1;
    std::set<std::pair<int,int>> coordinates2;
    std::set<std::pair<int,int>>* coords = &coordinates1;

    while (std::getline(file, line)) {
        std::string input = line;
        std::string instruct = "";
        for (char p : input){
            if (p == ','){
                instructions.push_back(instruct);
                instruct = "";
            }
            else{
                instruct += p;
            }
        }
        instructions.push_back(instruct);

        int pos[2] = {0,0};
        // R n L change X 
        // U n D change y
        for(string instruction : instructions){
            std::cout << instruction << "\n";
            if (instruction[0] == 'R'){
                int move_num = std::stoi(instruction.substr(1));
                for (int i = pos[0]; i <= pos[0] + move_num; i++){
                    std::pair<int,int> p = {i, pos[1]};
                    std::cout << "R " << p.first << " " << p.second << "\n";
                    (*coords).insert(p);
                }
                pos[0] += move_num;

            }
            else if(instruction[0] == 'L'){
                int move_num = std::stoi(instruction.substr(1));
                for (int i = pos[0]; i >= pos[0] - move_num; i--){
                    std::pair<int,int> p = {i, pos[1]};
                    (*coords).insert(p);
                    std::cout << "L " << p.first << " " << p.second << "\n";
                }
                pos[0] -= move_num;
            }
            else if(instruction[0] == 'U'){
                int move_num = std::stoi(instruction.substr(1));
                for (int i = pos[1]; i >= pos[1] - move_num; i--){
                    std::pair<int,int> p = {pos[0], i};
                    std::cout << "U " << p.first << " " << p.second << "\n";
                    (*coords).insert(p);
                }
                pos[1] -= move_num;
            }
            else if(instruction[0] == 'D'){
                int move_num = std::stoi(instruction.substr(1));
                for (int i = pos[1]; i <= pos[1] + move_num; i++){
                    std::pair<int,int> p = {pos[0], i};
                    std::cout << "D " << p.first << " " << p.second << "\n";
                    (*coords).insert(p);
                }
                pos[1] += move_num;
            }
        }
        coords = &coordinates2;
    }

    for (std::pair<int, int> c : coordinates1){
        if (coordinates2.count({c.first, c.second}) < 0){
            std::cout << c.first << " " << c.second << " Sum: " << c.first + c.second << "\n";
        }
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
    std::cout << part_one(file) << std::endl;

    return 0;
}
