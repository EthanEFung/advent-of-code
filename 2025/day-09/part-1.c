#include <stdio.h>
#include <stdlib.h>
#include <string.h>

unsigned long xCoor(int *coors, int i) {
	return coors[i * 2];
}
unsigned long yCoor(int *coors, int i) {
	return coors[i * 2 + 1];
}

int main(void)
{
	FILE *fp;
	fp = fopen("input.txt", "r");
	if (fp == NULL) {
		perror("Failed to open the file");
		return EXIT_FAILURE;
	}

	int *coors = malloc(sizeof(coors) * 2048);
	int len = 0;
	unsigned long x, y;
	while (fscanf(fp, "%lu,%lu", &x, &y) != EOF) {
		printf("%lu,%lu\n", x, y);
		coors[len++] = x;
		coors[len++] = y;
	}
	fclose(fp);
	coors = realloc(coors, sizeof(int *) * len);

	unsigned long best = 0;
	for (int i = 0; i < len / 2 - 1; i++) {
		for (int j = i + 1; j < len / 2; j++) {
			unsigned long ltX = xCoor(coors, i);
			unsigned long gtX = xCoor(coors, j);
			unsigned long ltY = yCoor(coors, i);
			unsigned long gtY = yCoor(coors, j);
			if (gtX < ltX) {
				unsigned long temp = ltX;
				ltX = gtX;
				gtX = temp;
			}
			if (gtY < ltY) {
				unsigned long temp = ltY;
				ltY = gtY;
				gtY = temp;
			}
			unsigned long area = (gtX - ltX + 1) * (gtY - ltY + 1);
			if (best < area) {
				printf("better: %lu,%lu - %lu,%lu\n", xCoor(coors,i), yCoor(coors,i), xCoor(coors,j), yCoor(coors,j));
				best = area;
			}
		}
	}
	printf("best: %lu\n", best);
}
