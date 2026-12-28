/* Parte 28 B de INVESTIGACION.md, prueba 2: dos agentes redundantes; uno falla a ratos.
 *
 *   cc -O3 -o redundant redundant.c -lm
 *   ./redundant [INDIVIDUOS] > redundantes.csv
 *
 * 5 señales, 4 acciones, una correcta por señal. Hay premio (1) si alguno acierta. Cada agente
 * elige con softmax de sus preferencias y aprende con (premio - lo esperado) sobre SU acción.
 * El agente A falta en una fracción 1 - q de los ensayos; B está siempre.
 * credito 1 (control R4): los dos aprenden como si hubieran hecho la acción que ganó.
 * Se mide sin aprender y exacto (con las probabilidades, sin azar): el premio esperado de los dos
 * juntos con A presente q del tiempo, y el de B solo.
 */
#include <math.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>

#define S 5
#define M 4
#define RATE 0.5
#define RATE_V 0.1

static uint64_t e;
static double random_(void) { /* splitmix64 */
    uint64_t z = (e += 0x9E3779B97F4A7C15ULL);
    z = (z ^ (z >> 30)) * 0xBF58476D1CE4E5B9ULL;
    z = (z ^ (z >> 27)) * 0x94D049BB133111EBULL;
    return ((z ^ (z >> 31)) >> 11) * 0x1.0p-53;
}
static void probs(const double *h, double *p) {
    double m = h[0], s = 0;
    for (int a = 1; a < M; a++) if (h[a] > m) m = h[a];
    for (int a = 0; a < M; a++) s += p[a] = exp(h[a] - m);
    for (int a = 0; a < M; a++) p[a] /= s;
}
static int choose(const double *p) {
    double u = random_();
    int a = 0;
    while (a < M - 1 && u >= p[a]) u -= p[a++];
    return a;
}

int main(int argc, char **argv) {
    int n = argc > 1 ? atoi(argv[1]) : 2000;
    const double Q[] = {0, .1, .2, .3, .4, .5, .6, .7, .8, .9, .95, 1};
    const int nq = 12, nt = 9;
    puts("credito,q,ensayos,individuo,juntos,solo");
    for (int cred = 0; cred < 2; cred++)
        for (int iq = 0; iq < nq; iq++)
            for (int i = 0; i < n; i++) {
                e = 1000003ULL * (uint64_t)i + 7919ULL * iq + 104729ULL * cred + 12345;
                double h[2][S][M] = {{{0}}}, v[S] = {0};
                int t = 0;
                for (int k = 0; k < nt; k++) {
                    int up_to = 50 << k;
                    for (; t < up_to; t++) {
                        int s = (int)(random_() * S), ac[2] = {-1, -1}, is_ok = s % M;
                        double p[2][M], failure = random_();
                        int is_in[2] = {failure < Q[iq], 1};
                        double r = 0;
                        for (int g = 0; g < 2; g++) {
                            probs(h[g][s], p[g]);
                            int a = choose(p[g]); /* tira el dado aunque falte: el azar no se corre */
                            if (is_in[g]) { ac[g] = a; if (a == is_ok) r = 1; }
                        }
                        double d = r - v[s];
                        v[s] += RATE_V * d;
                        for (int g = 0; g < 2; g++) {
                            if (!is_in[g]) continue;
                            int a = cred && r > 0 ? is_ok : ac[g];
                            for (int b = 0; b < M; b++) h[g][s][b] += RATE * d * ((b == a) - p[g][b]);
                        }
                    }
                    double j = 0, only = 0;
                    for (int s = 0; s < S; s++) {
                        double pa[M], pb[M];
                        probs(h[0][s], pa), probs(h[1][s], pb);
                        only += pb[s % M] / S;
                        j += (1 - (1 - Q[iq] * pa[s % M]) * (1 - pb[s % M])) / S;
                    }
                    printf("%d,%g,%d,%d,%.5f,%.5f\n", cred, Q[iq], up_to, i, j, only);
                }
            }
    return 0;
}
