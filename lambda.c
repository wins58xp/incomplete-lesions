/* Parte 37 de INVESTIGACION.md: el circuito ideal de cadena.c (con dueño) con la mezcla de reglas, TD(lambda).

     gcc -O3 -march=native -ffp-contract=off -o lambda lambda.c -lm
     ./lambda cotejo                  # para comparar con `circuito mezcla cotejo`: mezcla,semilla,region,salud,precision
     ./lambda teoria                  # L1 a L3: 5 mezclas, 20 individuos, 4 regiones, 4 niveles
     ./lambda ciega ARCHIVO           # lee un lambda por línea; escribe caso,salud,precision,precision_con_ruido, sin mostrar lambda
   Objetivo del paso t, al final del ensayo: r[t+1] + (1 - lambda) v[t+1] + lambda * objetivo del paso t+1. */
#include <math.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
enum { R = 4, T = 25, LUZ = 5, PREMIO = 20, L = T - LUZ };
static uint64_t mezclar(uint64_t h) {
  h ^= h >> 33; h *= 18397679294719823053ULL; h ^= h >> 33; h *= 14181476777654086739ULL; return h ^ (h >> 33);
}
static uint64_t huella(int s, int b, int n) {
  uint64_t h = 14695981039346656037ULL, v[3] = {(uint64_t)s, (uint64_t)b, (uint64_t)n};
  for (int i = 0; i < 3; i++) h = (h ^ v[i]) * 1099511628211ULL;
  return mezclar(h);
}
static int turno(int s, int b, int n) { return (int)((huella(s, b, n) >> 32) % 4); }
static float w[L];
static void ensayo(int s, int e, int k, int salud, float lam, float tasa, int omitir, int aprende, float *d) {
  float v[T], r[T], ant = 0;
  int est[T];
  for (int t = 0; t < T; t++) {
    int p = t - LUZ;
    est[t] = p < 0 || p % R != k || salud >= 4 || (salud > 0 && turno(s, 2 + k, e * T + t) < salud);
    v[t] = p >= 0 && est[t] ? w[p] : 0;
    r[t] = t == PREMIO && !omitir ? 1.0f : 0.0f;
    d[t] = r[t] + v[t] - ant;
    ant = v[t];
  }
  if (!aprende) return;
  float g = 0;
  for (int t = T - 1; t >= LUZ; t--) {
    if (est[t]) w[t - LUZ] += tasa * (g - v[t]);
    if (lam < 1) g = (1 - lam) * v[t] + lam * g;
    g += r[t];
  }
}
static double precision(const float *d) {
  double s = 0;
  for (int t = LUZ + 1; t < T; t++) s += fabs(d[t]);
  return s > 1e-6 ? fabs(d[PREMIO]) / s : 0;
}
static void medir(int s, int k, int q, float lam, double *limpia, double *sucia) {
  float d[T];
  memset(w, 0, sizeof w);
  for (int e = 0; e < 40000; e++) ensayo(s, e, k, q, lam, 0.01f, 0, 1, d);
  *limpia = *sucia = 0;
  for (int f = 0; f < 200; f++) {                       /* 200 ensayos sin premio, con los pesos quietos */
    ensayo(s, 40000 + f, k, q, lam, 0, 1, 0, d);
    *limpia += precision(d) / 200;
    for (int t = 0; t < T; t++) d[t] += 0.1f * (float)(2.0 * (double)(huella(s, 900 + q, f * T + t) >> 11) * 0x1.0p-53 - 1.0);  /* uniforme en +-0,1 */
    *sucia += precision(d) / 200;
  }
}
int main(int c, char **a) {
  double x, y;
  if (c == 2 && !strcmp(a[1], "cotejo")) {
    float d[T];
    for (int i = 0; i < 5; i++) for (int s = 0; s < 2; s++) for (int k = 0; k < R; k++) for (int q = 0; q < 4; q++) {
      memset(w, 0, sizeof w);
      for (int e = 0; e < 200; e++) ensayo(s, e, k, q, i * 0.25f, 0.1f, 0, 1, d);
      ensayo(s, 200, k, q, i * 0.25f, 0.1f, 1, 0, d);
      printf("%d,%d,%d,%d,%.6f\n", i, s, k + 1, q, precision(d));
    }
  } else if (c == 2 && !strcmp(a[1], "teoria")) {
    puts("mezcla,semilla,region,salud,precision,precision_con_ruido");
    for (int i = 0; i < 5; i++) for (int s = 0; s < 20; s++) for (int k = 0; k < R; k++) for (int q = 0; q < 4; q++) {
      medir(s, k, q, i * 0.25f, &x, &y);
      printf("%.2f,%d,%d,%d,%.6f,%.6f\n", i * 0.25, s, k + 1, q, x, y);
    }
  } else if (c == 3 && !strcmp(a[1], "ciega")) {
    FILE *f = fopen(a[2], "r");
    double lam;
    puts("caso,salud,precision,precision_con_ruido");
    for (int i = 0; f && fscanf(f, "%lf", &lam) == 1; i++) for (int q = 0; q < 3; q += 2) {
      medir(1000 + i, 3, q, (float)lam, &x, &y);
      printf("%d,%d,%.6f,%.6f\n", i, q, x, y);
    }
  } else return 1;
  return 0;
}
