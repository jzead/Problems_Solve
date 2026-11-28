#include <stdio.h>

int main()
{

    int a[15][15] = {0};

    int T, k, n;
    scanf("%d", &T);
    for (int i = 0; i < T; i++)
    {
        k = 0, n = 1;
        scanf("%d", &k);
        scanf("%d", &n);

        for (int i = 0; i <= 14; i++)
        {
            for (int j = 0; j <= 14; j++)
            {
                a[i][j] = j + 1;
            }
        }

        for (int i = 1; i <= 14; i++)
        {
            for (int j = 1; j <= 14; j++)
            {

                a[i][j] = a[i - 1][j] + a[i][j - 1];
            }
        }

        printf("%d\n", a[k][n - 1]);
    }

    return 0;
}