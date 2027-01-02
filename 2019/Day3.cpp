#include <iostream>
#include <fstream>
#include <string>
#include <unordered_set>
#include <vector>
#include <set>
#include <algorithm>
#include <cstdlib>
#include <map> 
using namespace std;

int part_one(std::istream& file){
    std::string line;
    std::set<std::pair<int,int>> coordinates1;
    std::set<std::pair<int,int>> coordinates2;
    std::set<std::pair<int,int>>* coords = &coordinates1;

    while (std::getline(file, line)) {
        std::string input = line;
        std::vector<std::string> instructions;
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
            if (instruction[0] == 'R'){
                int move_num = std::stoi(instruction.substr(1));
                for (int i = pos[0]; i <= pos[0] + move_num; i++){
                    std::pair<int,int> p = {i, pos[1]};
                    // std::cout << "R " << p.first << " " << p.second << "\n";
                    (*coords).insert(p);
                }
                pos[0] += move_num;

            }
            else if(instruction[0] == 'L'){
                int move_num = std::stoi(instruction.substr(1));
                for (int i = pos[0]; i >= pos[0] - move_num; i--){
                    std::pair<int,int> p = {i, pos[1]};
                    (*coords).insert(p);
                    // std::cout << "L " << p.first << " " << p.second << "\n";
                }
                pos[0] -= move_num;
            }
            else if(instruction[0] == 'U'){
                int move_num = std::stoi(instruction.substr(1));
                for (int i = pos[1]; i >= pos[1] - move_num; i--){
                    std::pair<int,int> p = {pos[0], i};
                    // std::cout << "U " << p.first << " " << p.second << "\n";
                    (*coords).insert(p);
                }
                pos[1] -= move_num;
            }
            else if(instruction[0] == 'D'){
                int move_num = std::stoi(instruction.substr(1));
                for (int i = pos[1]; i <= pos[1] + move_num; i++){
                    std::pair<int,int> p = {pos[0], i};
                    // std::cout << "D " << p.first << " " << p.second << "\n";
                    (*coords).insert(p);
                }
                pos[1] += move_num;
            }
        }
        (*coords).erase({0,0});
        coords = &coordinates2;
    }
    int ans = 5000;
    for (std::pair<int, int> c : coordinates1){
        if (coordinates2.count({c.first, c.second}) > 0){
            ans = std::min(ans, std::abs(c.first) + std::abs(c.second));
            // std::cout << c.first << " " << c.second << " Sum: " << c.first + c.second << "\n";
        }
    }
    return ans;
}

std::vector<std::string> split(std::string input){
    std::vector<std::string> instructions;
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
    return instructions;
}

int part_two(std::istream& file){
    std::string line;
    std::getline(file, line);
    std::string input = line;
    cout << input << "\n";
    std::vector<std::string> instructions = split(input);
    std::map<std::pair<int,int>, int> coord1_map;

    int pos[2] = {0,0};
    int steps = 1;
    // R n L change X 
    // U n D change y
    for(string instruction : instructions){
        if (instruction[0] == 'R'){
            int move_num = std::stoi(instruction.substr(1));
            for (int i = pos[0]+1; i <= pos[0] + move_num; i++){
                std::pair<int,int> p = {i, pos[1]};
                if (coord1_map.count(p)){continue;}
                // std::cout << "R " << p.first << " " << p.second << "\n";
                coord1_map[p] = steps;
                steps ++;
            }
            pos[0] += move_num;
        }
        else if(instruction[0] == 'L'){
            int move_num = std::stoi(instruction.substr(1));
            for (int i = pos[0]-1; i >= pos[0] - move_num; i--){
                std::pair<int,int> p = {i, pos[1]};
                if (coord1_map.count(p)){continue;}
                coord1_map[p] = steps;
                steps ++;
                // std::cout << "L " << p.first << " " << p.second << "\n";
            }
            pos[0] -= move_num;
        }
        else if(instruction[0] == 'U'){
            int move_num = std::stoi(instruction.substr(1));
            for (int i = pos[1]-1; i >= pos[1] - move_num; i--){
                std::pair<int,int> p = {pos[0], i};
                if (coord1_map.count(p)){continue;}
                // std::cout << "U " << p.first << " " << p.second << "\n";
                coord1_map[p] = steps;
                steps ++;
            }
            pos[1] -= move_num;
        }
        else if(instruction[0] == 'D'){
            int move_num = std::stoi(instruction.substr(1));
            for (int i = pos[1]+1; i <= pos[1] + move_num; i++){
                std::pair<int,int> p = {pos[0], i};
                if (coord1_map.count(p)){continue;}
                // std::cout << "D " << p.first << " " << p.second << "\n";
                coord1_map[p] = steps;
                steps ++;
            }
            pos[1] += move_num;
        }
    }
    coord1_map.erase({0,0});

    // for (auto [key, val] : coord1_map) {
    // cout << "(" << key.first << ", " << key.second << ") -> " << val << endl;
    // }

    std::getline(file, line);
    input = line;
    instructions = split(input);
    pos[0] = 0;
    pos[1] = 0;
    steps = 1;
    // R n L change X 
    // U n D change y
    int ans = 5000000;
    for(string instruction : instructions){
        if (instruction[0] == 'R'){
            int move_num = std::stoi(instruction.substr(1));
            for (int i = pos[0]+1; i <= pos[0] + move_num; i++){
                std::pair<int,int> p = {i, pos[1]};
                if (coord1_map.count(p)){
                    ans = std::min(ans, steps + coord1_map[p]);
                }
                // std::cout << "R " << p.first << " " << p.second << "\n";
                coord1_map[p] = steps;
                steps ++;
            }
            pos[0] += move_num;
        }
        else if(instruction[0] == 'L'){
            int move_num = std::stoi(instruction.substr(1));
            for (int i = pos[0]-1; i >= pos[0] - move_num; i--){
                std::pair<int,int> p = {i, pos[1]};
                if (coord1_map.count(p)){
                    ans = std::min(ans, steps + coord1_map[p]);
                }
                coord1_map[p] = steps;
                steps ++;
                // std::cout << "L " << p.first << " " << p.second << "\n";
            }
            pos[0] -= move_num;
        }
        else if(instruction[0] == 'U'){
            int move_num = std::stoi(instruction.substr(1));
            for (int i = pos[1]-1; i >= pos[1] - move_num; i--){
                std::pair<int,int> p = {pos[0], i};
                if (coord1_map.count(p)){
                    ans = std::min(ans, steps + coord1_map[p]);
                }
                // std::cout << "U " << p.first << " " << p.second << "\n";
                coord1_map[p] = steps;
                steps ++;
            }
            pos[1] -= move_num;
        }
        else if(instruction[0] == 'D'){
            int move_num = std::stoi(instruction.substr(1));
            for (int i = pos[1]+1; i <= pos[1] + move_num; i++){
                std::pair<int,int> p = {pos[0], i};
                if (coord1_map.count(p)){
                    ans = std::min(ans, steps + coord1_map[p]);
                }
                // std::cout << "D " << p.first << " " << p.second << "\n";
                coord1_map[p] = steps;
                steps ++;
            }
            pos[1] += move_num;
        }
    }
    
    return ans;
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
