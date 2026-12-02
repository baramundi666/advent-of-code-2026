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

    char next;
    int next_num, dist, step;
    int result = 0;
    int current_num = 0;
    for(int i=0; i<len; i++) {
        next = data[i];
        next_num = pattern_map[(int) next];
        dist = next_num - current_num;
        if(dist == 0) step = 6;
        else if(dist > 0) step = dist;
        else step = 6 + dist;
        result += step;
        current_num = (current_num + step) % 6;
        printf("step: %c %d\n", next, step);
    }
    
    printf("Result: %d\n", result);
    
    free(data);
    free(pattern_map);
    return 0;
}