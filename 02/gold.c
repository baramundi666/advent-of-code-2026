#include <stdio.h>
#include <stdlib.h>
#include <string.h>

void input(char* file_name, char* data) {
    FILE* file = fopen(file_name, "r");
    fgets(data, 2000, file);
    fclose(file);
}

int main() {
    char file_name[] = "input.txt";
    char* data = malloc(2000 * sizeof(char));
    input(file_name, data);
    int len = strlen(data);

    // roygbv
    // r - 0, o - 1, y - 2, g - 3, b - 4, v - 5
    int* pattern_map = malloc(200 * sizeof(int));
    pattern_map[114] = 0;
    pattern_map[111] = 1;
    pattern_map[121] = 2;
    pattern_map[103] = 3;
    pattern_map[98] = 4;
    pattern_map[118] = 5;

    int* count = malloc(6 * sizeof(int));
    for(int i=0; i<6; i++) {
        count[i] = 0;
    }
    for(int i=0; i<len; i++) {
        count[pattern_map[(int) data[i]]] += 1;
    }
    int non_zero_letters = 0;
    for(int i=0; i<6; i++) {
        if(count[i] != 0) non_zero_letters++;
    }

    int current_letter = 0;
    int next_letter;
    int result = 6 * count[0];
    count[0] = 0;
    for(int i=0; i<non_zero_letters; i++) {
        for(int step=5; step>0; step--) {
            next_letter = (current_letter + step) % 6;
            if(count[next_letter] > 0) {
                result += step;
                result += 6 * (count[next_letter] - 1);
                count[next_letter] = 0;
                current_letter = next_letter;
                printf("step: %d %d\n", next_letter, step);
                break;
            }
        }
    }
    
    
    printf("Result: %d\n", result);
    
    free(data);
    free(pattern_map);
    return 0;
}