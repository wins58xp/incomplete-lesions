/* Parte 37 de INVESTIGACION.md: el circuito ideal de chain.c (con dueño) con la mezcla de reglas, TD(lambda).

     gcc -O3 -march=native -ffp-contract=off -o lambda lambda.c -lm
     ./lambda cotejo                  # para comparar con `circuit blend check`: mezcla,semilla,region,salud,precision
     ./lambda teoria                  # L1 a L3: 5 mezclas, 20 individuos, 4 regiones, 4 niveles
     ./lambda ciega ARCHIVO           # lee un lambda por línea; escribe caso,salud,precision,precision_con_ruido, sin mostrar lambda
   Objetivo del paso t, al final del ensayo: r[t+1] + (1 - lambda) v[t+1] + lambda * objetivo del paso t+1. */
#include <math.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
enum { R = 4, T = 25, LIGHT = 5, REWARD = 20, L = T - LIGHT };
static uint64_t mix(uint64_t h) {
  h ^= h >> 33; h *= 18397679294719823053ULL; h ^= h >> 33; h *= 14181476777654086739ULL; return h ^ (h >> 33);
}
static uint64_t fingerprint(int s, int b, int n) {
  uint64_t h = 14695981039346656037ULL, v[3] = {(uint64_t)s, (uint64_t)b, (uint64_t)n};
  for (int i = 0; i < 3; i++) h = (h ^ v[i]) * 1099511628211ULL;
  return mix(h);
}
static int turn(int s, int b, int n) { return (int)((fingerprint(s, b, n) >> 32) % 4); }
static float w[L];
static void trial(int s, int e, int k, int health, float lam, float rate, int omitir, int learns, float *d) {
  float v[T], r[T], ant = 0;
  int est[T];
  for (int t = 0; t < T; t++) {
    int p = t - LIGHT;
    est[t] = p < 0 || p % R != k || health >= 4 || (health > 0 && turn(s, 2 + k, e * T + t) < health);
    v[t] = p >= 0 && est[t] ? w[p] : 0;
    r[t] = t == REWARD && !omitir ? 1.0f : 0.0f;
    d[t] = r[t] + v[t] - ant;
    ant = v[t];
  }
  if (!learns) return;
  float g = 0;
  for (int t = T - 1; t >= LIGHT; t--) {
    if (est[t]) w[t - LIGHT] += rate * (g - v[t]);
    if (lam < 1) g = (1 - lam) * v[t] + lam * g;
    g += r[t];
  }
}
static double precision(const float *d) {
  double s = 0;
  for (int t = LIGHT + 1; t < T; t++) s += fabs(d[t]);
  return s > 1e-6 ? fabs(d[REWARD]) / s : 0;
}
static void measure(int s, int k, int q, float lam, double *clean, double *dirty) {
  float d[T];
  memset(w, 0, sizeof w);
  for (int e = 0; e < 40000; e++) trial(s, e, k, q, lam, 0.01f, 0, 1, d);
  *clean = *dirty = 0;
  for (int f = 0; f < 200; f++) {                       /* 200 ensayos sin premio, con los pesos quietos */
    trial(s, 40000 + f, k, q, lam, 0, 1, 0, d);
    *clean += precision(d) / 200;
    for (int t = 0; t < T; t++) d[t] += 0.1f * (float)(2.0 * (double)(fingerprint(s, 900 + q, f * T + t) >> 11) * 0x1.0p-53 - 1.0);  /* uniforme en +-0,1 */
    *dirty += precision(d) / 200;
  }
}
int main(int c, char **a) {
  double x, y;
  if (c == 2 && !strcmp(a[1], "cotejo")) {
    float d[T];
    for (int i = 0; i < 5; i++) for (int s = 0; s < 2; s++) for (int k = 0; k < R; k++) for (int q = 0; q < 4; q++) {
      memset(w, 0, sizeof w);
      for (int e = 0; e < 200; e++) trial(s, e, k, q, i * 0.25f, 0.1f, 0, 1, d);
      trial(s, 200, k, q, i * 0.25f, 0.1f, 1, 0, d);
      printf("%d,%d,%d,%d,%.6f\n", i, s, k + 1, q, precision(d));
    }
  } else if (c == 2 && !strcmp(a[1], "teoria")) {
    puts("mezcla,semilla,region,salud,precision,precision_con_ruido");
    for (int i = 0; i < 5; i++) for (int s = 0; s < 20; s++) for (int k = 0; k < R; k++) for (int q = 0; q < 4; q++) {
      measure(s, k, q, i * 0.25f, &x, &y);
      printf("%.2f,%d,%d,%d,%.6f,%.6f\n", i * 0.25, s, k + 1, q, x, y);
    }
  } else if (c == 3 && !strcmp(a[1], "ciega")) {
    FILE *f = fopen(a[2], "r");
    double lam;
    puts("caso,salud,precision,precision_con_ruido");
    for (int i = 0; f && fscanf(f, "%lf", &lam) == 1; i++) for (int q = 0; q < 3; q += 2) {
      measure(1000 + i, 3, q, (float)lam, &x, &y);
      printf("%d,%d,%.6f,%.6f\n", i, q, x, y);
    }
  } else return 1;
  return 0;
}
