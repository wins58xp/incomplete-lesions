/* Parte 38 de INVESTIGACION.md: un laberinto de 1.000 lugares y una red de 500 módulos que aprende a predecir el premio.

     gcc -O3 -march=native -o maze maze.c -lm
     ./maze teoria DESDE HASTA                  # lo que predice la teoría, sin entrenar nada
     ./maze sana TASA PASEOS DESDE HASTA        # solo la red sana, para elegir la tasa y los paseos
     ./maze correr TASA PASEOS DESDE HASTA      # CSV: lambda,cubre,salud,semilla,precision,error

   25 momentos con 40 lugares cada uno. De cada lugar se pasa a uno de 3 lugares del momento siguiente, al azar. Los enlaces
   son distintos en cada individuo. El último lugar paga 1 con una probabilidad propia, entre 0,5 y 1.
   Cada módulo (4 unidades tanh; entradas y salidas aprenden) ve 2 lugares de un momento. El valor es la suma de los presentes.
   La región dañada son `covers` de cada 20 módulos en los momentos 4, 9, 14 y 19. Falla entera, momento por momento, y funciona
   salud/4 del tiempo. Aprende cuando está, hacia premio + (1 - lambda) V siguiente + lambda objetivo siguiente. */
#include <math.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
enum { L = 25, A = 40, S = L * A, M = S / 2, U = 4, E = 3 };
static uint64_t z;
static double random_(void) {
  uint64_t x = (z += 0x9E3779B97F4A7C15ULL);
  x = (x ^ (x >> 30)) * 0xBF58476D1CE4E5B9ULL; x = (x ^ (x >> 27)) * 0x94D049BB133111EBULL;
  return ((x ^ (x >> 31)) >> 11) * 0x1.0p-53;
}
static int sig[S][E], its_own[S];
static double pays[A];
static float en[M][U][2], out_[M][U];
static void world(int s, int covers) {
  z = 1000003ULL * (uint64_t)s + 11;
  for (int l = 0; l < L - 1; l++) for (int a = 0; a < A; a++) for (int e = 0; e < E;) {
    int b = (l + 1) * A + (int)(random_() * A), r = 0;
    for (int f = 0; f < e; f++) r |= sig[l * A + a][f] == b;
    if (!r) sig[l * A + a][e++] = b;
  }
  for (int a = 0; a < A; a++) pays[a] = .5 + .5 * random_();
  for (int m = 0; m < M; m++) for (int u = 0; u < U; u++) { out_[m][u] = 0; for (int i = 0; i < 2; i++) en[m][u][i] = (float)(random_() - .5); }
  for (int p = 0; p < S; p++) its_own[p] = p / A % 5 == 4 && p / A < L - 1 && p % A / 2 < covers;   /* el módulo es p / 2 */
}
static void paseo(int *c) { c[0] = (int)(random_() * A); for (int l = 1; l < L; l++) c[l] = sig[c[l - 1]][(int)(random_() * E)]; }
static double prec(const double *v) {
  double s = v[L - 1];
  for (int l = 1; l < L; l++) s += fabs(v[l] - v[l - 1]);
  return s > 1e-9 ? v[L - 1] / s : 0;
}
static float red(int p, float *h) {
  float v = 0;
  for (int u = 0; u < U; u++) { h[u] = tanhf(en[p / 2][u][p % 2]); v += out_[p / 2][u] * h[u]; }
  return v;
}
static double view[S];                                        /* valor verdadero */
static void truth(void) {
  for (int p = S - 1; p >= 0; p--) { view[p] = p >= S - A ? pays[p - S + A] : 0; if (p < S - A) for (int e = 0; e < E; e++) view[p] += view[sig[p][e]] / E; }
}
static double theory(int s, int covers, double q, double lam) { /* punto final exacto; la media, con 20.000 paseos */
  static double g[S];
  int c[L]; double v[L], t = 0;
  world(s, covers);
  for (int p = S - 1; p >= 0; p--) {
    g[p] = p >= S - A ? pays[p - S + A] : 0;
    if (p < S - A) for (int e = 0; e < E; e++) { int n = sig[p][e]; g[p] += g[n] * (its_own[n] ? lam + (1 - lam) * q : 1) / E; }
  }
  for (int i = 0; i < 20000; i++) {
    paseo(c);
    for (int l = 0; l < L; l++) v[l] = its_own[c[l]] && random_() >= q ? 0 : g[c[l]];
    t += prec(v) / 20000;
  }
  return t;
}
static void train(int s, int covers, int health, float lam, float rate, int paseos, double *pr, double *er) {
  int c[L], est[L]; float h[L][U], v[L];
  world(s, covers); truth();
  for (int i = 0; i < paseos; i++) {
    paseo(c);
    for (int l = 0; l < L; l++) { est[l] = !its_own[c[l]] || random_() * 4 < health; v[l] = est[l] ? red(c[l], h[l]) : 0; }
    float g = random_() < pays[c[L - 1] - S + A];
    float t = rate * (i < paseos / 2 ? 1 : 2.0f * (paseos - i) / paseos);   /* la segunda mitad, bajando hasta 0 */
    for (int l = L - 1; l >= 0; l--) {
      if (est[l]) {
        float d = t * (g - v[l]); int m = c[l] / 2, k = c[l] % 2;
        for (int u = 0; u < U; u++) { float o = out_[m][u]; out_[m][u] += d * h[l][u]; en[m][u][k] += d * o * (1 - h[l][u] * h[l][u]); }
      }
      g = (1 - lam) * v[l] + lam * g;
    }
  }
  *pr = *er = 0;
  for (int i = 0; i < 4000; i++) {
    double w[L];
    paseo(c);
    for (int l = 0; l < L; l++) { w[l] = its_own[c[l]] && random_() * 4 >= health ? 0 : red(c[l], h[l]); *er += fabs(w[l] - view[c[l]]) / L / 4000; }
    *pr += prec(w) / 4000;
  }
}
int main(int n, char **a) {
  static const int C[5] = {4, 8, 12, 16, 20};
  double p, e;
  if (n == 4 && !strcmp(a[1], "teoria")) {
    puts("lambda,cubre,salud,semilla,precision");
    for (int i = 0; i < 5; i++) for (int j = 0; j < 5; j++) for (int q = 0; q < 5; q++) for (int s = atoi(a[2]); s < atoi(a[3]); s++)
      if (q < 4 || !j) printf("%g,%d,%d,%d,%.6f\n", i * .25, C[j], q, s, theory(s, C[j], q / 4., i * .25));
  } else if (n == 6) {
    float rate = (float)atof(a[2]); int pas = atoi(a[3]), intact = !strcmp(a[1], "sana");
    puts("lambda,cubre,salud,semilla,precision,error");
    for (int i = 0; i < 3; i++) for (int s = atoi(a[4]); s < atoi(a[5]); s++) for (int j = 0; j < (intact ? 1 : 5); j++) for (int q = intact ? 4 : 0; q < 5; q += 2) {
      if (!intact && q == 4 && j) continue;
      train(s, C[j], q, i * .5f, rate, pas, &p, &e);
      printf("%g,%d,%d,%d,%.6f,%.6f\n", i * .5, C[j], q, s, p, e); fflush(stdout);
    }
  } else return 1;
  return 0;
}
