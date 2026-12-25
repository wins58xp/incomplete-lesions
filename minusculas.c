/* Parte 30 de INVESTIGACION.md: lesiones muy pequeñas en una red que sigue aprendiendo.

   La red de módulos de modulos.scar (variante sin normalización), con el mismo azar (hash4), los mismos ejemplos, pesos
   iniciales y tasa. Formas de daño: 0 se equivoca a ratos, 1 se calla a ratos, 2 queda debilitada
   (pierde unidades), 3 queda debilitada pareja (todas sus unidades rinden menos).

     gcc -O3 -march=native -o minusculas minusculas.c -lm
     ./minusculas control S            # medidas m0 desde cero, para cotejar con corrida_continua/modulos_continua.csv
     ./minusculas correr DESDE HASTA   # CSV: semilla,aprende,forma,octavos,mascara,precision
     ./minusculas pareja DESDE HASTA   # lo mismo con la forma 3 (después de ver el resultado), niveles 1/2 y 1/8
   octavos: salud que le queda a cada módulo lesionado (0 a 7). mascara: bit k = módulo k sano. */
#include <math.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#define PI 3.141592653589793
enum { K = 6, U = 4, PASOS = 20000, PRUEBA = 20000 };
static const int NK[K] = {2, 2, 1, 1, 3, 0}, C[K][3] = {{0, 1}, {0, 1}, {2}, {3}, {0, 1, 3}, {0}};
typedef struct { double w[K][U][3], b[K][U], v[K][U], sesgo; } Red;
static double X[2 * PASOS][4], Y[2 * PASOS], XP[PRUEBA][4], YP[PRUEBA];
static uint8_t T[K][2 * PASOS], TP[K][PRUEBA];   /* turno 0..7 */
static uint16_t O[K][2 * PASOS], OP[K][PRUEBA];  /* de qué otro ejemplo sale lo equivocado */

static uint64_t mezclar(uint64_t h) {
  h ^= h >> 33; h *= 18397679294719823053ULL; h ^= h >> 33; h *= 14181476777654086739ULL; return h ^ (h >> 33);
}
static uint64_t hash4(uint64_t a, uint64_t b, uint64_t c, uint64_t d) {
  uint64_t h = 14695981039346656037ULL, v[4] = {a, b, c, d};
  for (int i = 0; i < 4; i++) h = (h ^ v[i]) * 1099511628211ULL;
  return mezclar(h);
}
static double uni(int a, int b, int c, int d) { return (double)(hash4(a, b, c, d) >> 11) / 9007199254740992.0; }
static inline double th(double z) { double t = exp(-2 * fabs(z)), r = (1 - t) / (1 + t); return z < 0 ? -r : r; }
static void ejemplo(int s, int rama, int n, double *x, double *y) {
  for (int i = 0; i < 4; i++) x[i] = 2 * uni(s, rama, n, i) - 1;
  *y = sin(PI * x[0]) * x[1] + 0.8 * th(2 * x[2]) + 0.15 * x[3];
}
static int turno(int s, int k, int n) { return (int)((hash4(s, 10 + k, n, 0) >> 32) % 4) * 2 + (int)((hash4(s, 20 + k, n, 0) >> 32) % 2); }
static void preparar(int s) {
  for (int n = 0; n < 2 * PASOS; n++) {
    ejemplo(s, 0, n, X[n], &Y[n]);
    for (int k = 0; k < K; k++) { T[k][n] = turno(s, k, n); O[k][n] = (hash4(s, 30 + k, n, 0) >> 32) % PASOS; }
  }
  for (int n = 0; n < PRUEBA; n++) {
    ejemplo(s, 1, n, XP[n], &YP[n]);
    for (int k = 0; k < K; k++) { TP[k][n] = turno(s, k, 1000000 + n); OP[k][n] = (hash4(s, 40 + k, n, 0) >> 32) % PRUEBA; }
  }
}
static void iniciar(int s, Red *r) {
  memset(r, 0, sizeof *r);
  int base = 0;
  for (int k = 0; k < K; k++) for (int u = 0; u < U; u++) {
    int nk = NK[k];
    for (int i = 0; i < nk; i++) r->w[k][u][i] = 2 * uni(s, 5, base + i, 0) - 1;
    r->v[k][u] = 0.2 * uni(s, 5, base + nk + 1, 0) - 0.1;
    if (k == K - 1) r->b[k][u] = 4 * uni(s, 5, base + nk, 0) - 2;
    base += nk + 2;
  }
}
/* activa: ganancia de cada unidad; mal[k]: el módulo entrega lo de otro ejemplo */
static inline double adelante(const Red *r, const double *x, double g[K][U], const double *otro[K], double h[K][U]) {
  double s = 0;
  for (int k = 0; k < K; k++) {
    const double *e = otro[k] ? otro[k] : x;
    for (int u = 0; u < U; u++) {
      if (g[k][u] <= 0) { h[k][u] = 0; continue; }
      double z = r->b[k][u];
      for (int i = 0; i < NK[k]; i++) z += r->w[k][u][i] * e[C[k][i]];
      h[k][u] = g[k][u] * th(z);
      s += r->v[k][u] * h[k][u];
    }
  }
  return r->sesgo + s;
}
static inline void estado(int forma, int oct, int mask, int k, int t, const double *oe, double g[U], const double **otro) {
  *otro = 0;
  double q = 4;
  if (!(mask >> k & 1)) {
    if (forma == 3) { for (int u = 0; u < U; u++) g[u] = oct / 8.0; return; }
    if (forma == 2) q = oct / 2.0;
    else if (t >= oct) { if (forma == 1) q = 0; else *otro = oe; }
  }
  for (int u = 0; u < U; u++) { double a = q - u; g[u] = a < 0 ? 0 : a > 1 ? 1 : a; }
}
static void entrenar(Red *r, int desde, int forma, int oct, int mask) {
  double g[K][U], h[K][U]; const double *otro[K];
  int corte = PASOS - PASOS / 4;
  for (int m = 0; m < PASOS; m++) {
    int n = desde + m;
    for (int k = 0; k < K; k++) estado(forma, oct, mask, k, T[k][n], X[O[k][n]], g[k], &otro[k]);
    double err = adelante(r, X[n], g, otro, h) - Y[n], tasa = m < corte ? 0.05 : 0.05 * ((double)(PASOS - m) / (PASOS - corte)), te = tasa * err;
    for (int k = 0; k < K; k++) for (int u = 0; u < U; u++) if (g[k][u] > 0) {
      double a = h[k][u], v = r->v[k][u];
      r->v[k][u] = v - te * a;
      if (otro[k] || k == K - 1) continue; /* no aprende de lo que no hizo; ruido tiene la actividad fija */
      double dz = te * v * (g[k][u] - a * a / g[k][u]);
      for (int i = 0; i < NK[k]; i++) r->w[k][u][i] -= dz * X[n][C[k][i]];
      r->b[k][u] -= dz;
    }
    r->sesgo -= te;
  }
}
static double precision(const Red *r, int forma, int oct, int mask, int np) {
  double g[K][U], h[K][U], e = 0, my = 0, var = 0; const double *otro[K];
  for (int n = 0; n < np; n++) {
    for (int k = 0; k < K; k++) estado(forma, oct, mask, k, TP[k][n], XP[OP[k][n]], g[k], &otro[k]);
    double d = adelante(r, XP[n], g, otro, h) - YP[n];
    e += d * d; my += YP[n];
  }
  my /= np;
  for (int n = 0; n < np; n++) var += (YP[n] - my) * (YP[n] - my);
  return 1 - e / var;
}
int main(int c, char **a) {
  if (c == 3 && !strcmp(a[1], "control")) {
    int s = atoi(a[2]); preparar(s);
    for (int oct = 0; oct < 8; oct += 4) for (int q = 0; q < 64; q += 7) {
      Red r; iniciar(s, &r); entrenar(&r, 0, 2, oct, q);
      printf("%d,%d,%d,%.9f\n", s, oct, q, precision(&r, 2, oct, q, 500));
    }
    return 0;
  }
  if (c != 4) return 1;
  int pareja = !strcmp(a[1], "pareja");
  for (int s = atoi(a[2]); s < atoi(a[3]); s++) {
    Red r0; preparar(s); iniciar(s, &r0); entrenar(&r0, 0, 0, 8, 63);
    static const int OCT[4] = {0, 4, 6, 7};
    for (int ap = 0; ap < 2; ap++) for (int f = pareja ? 3 : 0; f < (pareja ? 4 : 3); f++) for (int j = pareja; j < 4; j += 1 + pareja) for (int q = 0; q < 64; q++) {
      Red r = r0;
      if (ap) entrenar(&r, PASOS, f, OCT[j], q);
      printf("%d,%d,%d,%d,%d,%.9f\n", s, ap, f, OCT[j], q, precision(&r, f, OCT[j], q, PRUEBA));
    }
    fflush(stdout);
  }
}
