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

    int* max_id = malloc(3 * sizeof(int));
    for(int j=0; j<3; j++) {
        max_id[j] = -1;
    }

    
    for(int j=0; j<3; j++) {
        int curr_max = -1;
        for(int k=0; k<diff; k++) {
            if(k!=max_id[0] && k!=max_id[1] && k!=max_id[2]) {
                if(count[k] > curr_max) {
                    max_id[j] = k;
                    curr_max = count[k];
                }
            }
        }
    }

    int result = (min_+max_id[0]) * (min_+max_id[1]) * (min_+max_id[2]);
    printf("Result: %d\n", result);
    printf("min_: %d\n", min_);
    printf("max_id0: %d\n", max_id[0]);
    printf("max_id1: %d\n", max_id[1]);
    printf("max_id2: %d\n", max_id[2]);
    
    free(list);
    free(count);
    free(max_id);
    return 0;
}