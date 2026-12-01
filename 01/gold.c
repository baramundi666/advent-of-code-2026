#include <stdio.h>
#include <stdlib.h>

int input(char* file_name, int* data) {
    int len = 0;
    char* c = malloc(100 * sizeof(char));
    FILE* file = fopen(file_name, "r");

    while (fgets(c, 100, file) != NULL){
        data[len] = atoi(c);
        len++;
    }

    free(c);
    fclose(file);
    return len;
}

int main() {
    char file_name[] = "input.txt";
    int* list = malloc(3000 * sizeof(int));
    int i = input(file_name, list);
    

    int max_ = list[0];
    int min_ = list[0];

    for(int j=0; j<i; j++) {
        if(list[j] > max_) {
            max_ = list[j];
        } else if (list[j] < min_) {
            min_ = list[j];
        }
    }

    int diff = max_ - min_;

    int* count = malloc(diff * sizeof(int));
    for(int j=0; j<diff; j++) {
        count[j] = 0;
    }
    for(int j=0; j<i; j++) {
        count[list[j] - min_] += 1;
    }

    int* min_id = malloc(3 * sizeof(int));
    for(int j=0; j<3; j++) {
        min_id[j] = -1;
    }

    int global_max = 0;
    for(int j=0; j<diff; j++) {
        if(count[j] > global_max) {
            global_max = count[j];
        }
    }

    
    for(int j=0; j<3; j++) {
        int curr_min = global_max;
        for(int k=0; k<diff; k++) {
            if(k!=min_id[0] && k!=min_id[1] && k!=min_id[2]) {
                if(count[k]!= 0 && count[k] < curr_min) {
                    min_id[j] = k;
                    curr_min = count[k];
                }
            }
        }
    }

    int result = (min_+min_id[0]) * (min_+min_id[1]) * (min_+min_id[2]);
    printf("Result: %d\n", result);
    printf("min_: %d\n", min_);
    printf("min_id0: %d\n", min_id[0]);
    printf("min_id1: %d\n", min_id[1]);
    printf("min_id2: %d\n", min_id[2]);
    
    free(list);
    free(count);
    free(min_id);
    return 0;
}