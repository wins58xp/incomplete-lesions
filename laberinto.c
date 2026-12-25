/* Parte 38 de INVESTIGACION.md: un laberinto de 1.000 lugares y una red de 500 módulos que aprende a predecir el premio.

     gcc -O3 -march=native -o laberinto laberinto.c -lm
     ./laberinto teoria DESDE HASTA                  # lo que predice la teoría, sin entrenar nada
     ./laberinto sana TASA PASEOS DESDE HASTA        # solo la red sana, para elegir la tasa y los paseos
     ./laberinto correr TASA PASEOS DESDE HASTA      # CSV: lambda,cubre,salud,semilla,precision,error

   25 momentos con 40 lugares cada uno. De cada lugar se pasa a uno de 3 lugares del momento siguiente, al azar. Los enlaces
   son distintos en cada individuo. El último lugar paga 1 con una probabilidad propia, entre 0,5 y 1.
   Cada módulo (4 unidades tanh; entradas y salidas aprenden) ve 2 lugares de un momento. El valor es la suma de los presentes.
   La región dañada son `cubre` de cada 20 módulos en los momentos 4, 9, 14 y 19. Falla entera, momento por momento, y funciona
   salud/4 del tiempo. Aprende cuando está, hacia premio + (1 - lambda) V siguiente + lambda objetivo siguiente. */
#include <math.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
enum { L = 25, A = 40, S = L * A, M = S / 2, U = 4, E = 3 };
static uint64_t z;
static double azar(void) {
  uint64_t x = (z += 0x9E3779B97F4A7C15ULL);
  x = (x ^ (x >> 30)) * 0xBF58476D1CE4E5B9ULL; x = (x ^ (x >> 27)) * 0x94D049BB133111EBULL;
  return ((x ^ (x >> 31)) >> 11) * 0x1.0p-53;
}
static int sig[S][E], suya[S];
static double paga[A];
static float en[M][U][2], sal[M][U];
static void mundo(int s, int cubre) {
  z = 1000003ULL * (uint64_t)s + 11;
  for (int l = 0; l < L - 1; l++) for (int a = 0; a < A; a++) for (int e = 0; e < E;) {
    int b = (l + 1) * A + (int)(azar() * A), r = 0;
    for (int f = 0; f < e; f++) r |= sig[l * A + a][f] == b;
    if (!r) sig[l * A + a][e++] = b;
  }
  for (int a = 0; a < A; a++) paga[a] = .5 + .5 * azar();
  for (int m = 0; m < M; m++) for (int u = 0; u < U; u++) { sal[m][u] = 0; for (int i = 0; i < 2; i++) en[m][u][i] = (float)(azar() - .5); }
  for (int p = 0; p < S; p++) suya[p] = p / A % 5 == 4 && p / A < L - 1 && p % A / 2 < cubre;   /* el módulo es p / 2 */
}
static void paseo(int *c) { c[0] = (int)(azar() * A); for (int l = 1; l < L; l++) c[l] = sig[c[l - 1]][(int)(azar() * E)]; }
static double prec(const double *v) {
  double s = v[L - 1];
  for (int l = 1; l < L; l++) s += fabs(v[l] - v[l - 1]);
  return s > 1e-9 ? v[L - 1] / s : 0;
}
static float red(int p, float *h) {
  float v = 0;
  for (int u = 0; u < U; u++) { h[u] = tanhf(en[p / 2][u][p % 2]); v += sal[p / 2][u] * h[u]; }
  return v;
}
static double ver[S];                                        /* valor verdadero */
static void verdad(void) {
  for (int p = S - 1; p >= 0; p--) { ver[p] = p >= S - A ? paga[p - S + A] : 0; if (p < S - A) for (int e = 0; e < E; e++) ver[p] += ver[sig[p][e]] / E; }
}
static double teoria(int s, int cubre, double q, double lam) { /* punto final exacto; la media, con 20.000 paseos */
  static double g[S];
  int c[L]; double v[L], t = 0;
  mundo(s, cubre);
  for (int p = S - 1; p >= 0; p--) {
    g[p] = p >= S - A ? paga[p - S + A] : 0;
    if (p < S - A) for (int e = 0; e < E; e++) { int n = sig[p][e]; g[p] += g[n] * (suya[n] ? lam + (1 - lam) * q : 1) / E; }
  }
  for (int i = 0; i < 20000; i++) {
    paseo(c);
    for (int l = 0; l < L; l++) v[l] = suya[c[l]] && azar() >= q ? 0 : g[c[l]];
    t += prec(v) / 20000;
  }
  return t;
}
static void entrenar(int s, int cubre, int salud, float lam, float tasa, int paseos, double *pr, double *er) {
  int c[L], est[L]; float h[L][U], v[L];
  mundo(s, cubre); verdad();
  for (int i = 0; i < paseos; i++) {
    paseo(c);
    for (int l = 0; l < L; l++) { est[l] = !suya[c[l]] || azar() * 4 < salud; v[l] = est[l] ? red(c[l], h[l]) : 0; }
    float g = azar() < paga[c[L - 1] - S + A];
    float t = tasa * (i < paseos / 2 ? 1 : 2.0f * (paseos - i) / paseos);   /* la segunda mitad, bajando hasta 0 */
    for (int l = L - 1; l >= 0; l--) {
      if (est[l]) {
        float d = t * (g - v[l]); int m = c[l] / 2, k = c[l] % 2;
        for (int u = 0; u < U; u++) { float o = sal[m][u]; sal[m][u] += d * h[l][u]; en[m][u][k] += d * o * (1 - h[l][u] * h[l][u]); }
      }
      g = (1 - lam) * v[l] + lam * g;
    }
  }
  *pr = *er = 0;
  for (int i = 0; i < 4000; i++) {
    double w[L];
    paseo(c);
    for (int l = 0; l < L; l++) { w[l] = suya[c[l]] && azar() * 4 >= salud ? 0 : red(c[l], h[l]); *er += fabs(w[l] - ver[c[l]]) / L / 4000; }
    *pr += prec(w) / 4000;
  }
}
int main(int n, char **a) {
  static const int C[5] = {4, 8, 12, 16, 20};
  double p, e;
  if (n == 4 && !strcmp(a[1], "teoria")) {
    puts("lambda,cubre,salud,semilla,precision");
    for (int i = 0; i < 5; i++) for (int j = 0; j < 5; j++) for (int q = 0; q < 5; q++) for (int s = atoi(a[2]); s < atoi(a[3]); s++)
      if (q < 4 || !j) printf("%g,%d,%d,%d,%.6f\n", i * .25, C[j], q, s, teoria(s, C[j], q / 4., i * .25));
  } else if (n == 6) {
    float tasa = (float)atof(a[2]); int pas = atoi(a[3]), sana = !strcmp(a[1], "sana");
    puts("lambda,cubre,salud,semilla,precision,error");
    for (int i = 0; i < 3; i++) for (int s = atoi(a[4]); s < atoi(a[5]); s++) for (int j = 0; j < (sana ? 1 : 5); j++) for (int q = sana ? 4 : 0; q < 5; q += 2) {
      if (!sana && q == 4 && j) continue;
      entrenar(s, C[j], q, i * .5f, tasa, pas, &p, &e);
      printf("%g,%d,%d,%d,%.6f,%.6f\n", i * .5, C[j], q, s, p, e); fflush(stdout);
    }
  } else return 1;
  return 0;
}
