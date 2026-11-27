# Fiche Complète de Rappels Mathématiques & Algorithmiques
**SAE Cryptographie sur Courbes Elliptiques — BUT 2 Informatique (Semestre 4)**

---

## Guide d'étude et de préparation à la soutenance
Ce document détaille l'ensemble des fondements mathématiques et algorithmiques exigés lors de la soutenance (épreuve machine et passage au tableau). Chaque étudiant est autorisé à préparer et à utiliser **une feuille A4 manuscrite recto-verso personnelle** le jour J.

---

## 1. Arithmétique Modulaire dans l'Anneau $\mathbb{Z}/n\mathbb{Z}$

### 1.1. Division euclidienne et congruences
Soit $n \in \mathbb{N}^*$ un entier strictement positif appelé le **module**. Pour tout entier $a \in \mathbb{Z}$, la division euclidienne de $a$ par $n$ donne d'uniques entiers $q, r$ tels que :
$$a = q \cdot n + r \quad \text{avec} \quad 0 \le r < n$$

On note $a \equiv b \pmod n$ (ou $a = b [n]$) si $n$ divise la différence $a - b$, ce qui équivaut à dire que $a$ et $b$ ont le même reste $r$ dans la division par $n$.
L'ensemble des classes de restes forme l'anneau $\mathbb{Z}/n\mathbb{Z} = \{0, 1, \dots, n-1\}$.

En Python, l'opérateur `%` calcule toujours le reste euclidien positif : par exemple `-5 % 97 == 92`.

---

### 1.2. Inversibilité et Théorème de Bachet-Bézout
Contrairement à l'addition et la multiplication qui sont toujours définies dans $\mathbb{Z}/n\mathbb{Z}$, la « division » modulaire nécessite de multiplier par un **inverse modulaire**.
L'inverse d'un entier $a$ modulo $n$ est l'unique entier $u \in \{1, \dots, n-1\}$ tel que :
$$a \cdot u \equiv 1 \pmod n \quad (\text{noté } a^{-1} \pmod n)$$

**Théorème fondamental :** Un entier $a$ admet un inverse modulo $n$ **si et seulement si** $a$ et $n$ sont premiers entre eux :
$$\text{pgcd}(a, n) = 1$$

Le théorème de Bachet-Bézout assure alors l'existence de deux entiers relatifs $(u, v) \in \mathbb{Z}^2$ tels que :
$$a \cdot u + n \cdot v = \text{pgcd}(a, n)$$
Lorsque $\text{pgcd}(a, n) = 1$, l'égalité devient $a \cdot u + n \cdot v = 1 \implies a \cdot u \equiv 1 \pmod n$. Le coefficient $u$ ramené dans $[0, n-1]$ via $u \pmod n$ est donc l'inverse modulaire recherché. Si $\text{pgcd}(a, n) \neq 1$, $a$ n'est pas inversible.

---

### 1.3. Algorithme d'Euclide Étendu
Pour calculer l'inverse $a^{-1} \pmod n$, on résout l'équation de Bézout via l'algorithme d'Euclide étendu :

#### Algorithme pas à pas
On maintient à chaque étape deux équations de Bézout :
$$r_0 = a \cdot u_0 + n \cdot v_0 \quad \text{et} \quad r_1 = a \cdot u_1 + n \cdot v_1$$

Initialisation : $(r_0, u_0, v_0) = (a, 1, 0)$ et $(r_1, u_1, v_1) = (n, 0, 1)$.
Tant que $r_1 \neq 0$ :
1. Quotient : $q = r_0 // r_1$
2. Mise à jour simultanée :
   * $(r_0, r_1) = (r_1, r_0 - q \cdot r_1)$
   * $(u_0, u_1) = (u_1, u_0 - q \cdot u_1)$
   * $(v_0, v_1) = (v_1, v_0 - q \cdot v_1)$

En fin d'algorithme, $r_0 = \text{pgcd}(a, n)$. Si $r_0 = 1$, le coefficient $u_0 \pmod n$ est l'inverse recherché.

#### Exemple numérique détaillé : calcul de $12^{-1} \pmod{97}$
On cherche l'inverse de $12$ modulo $97$ ($a = 12$, $n = 97$, avec $\text{pgcd}(12, 97) = 1$) :

| Étape | $r$ | $q$ | $u$ | Relation $r = 12 u + 97 v$ |
|---|---|---|---|---|
| Init 0 | 12 | — | 1 | $12 = 12(1) + 97(0)$ |
| Init 1 | 97 | — | 0 | $97 = 12(0) + 97(1)$ |
| 1 | 1 | $97 // 12 = 8$ | $0 - 8(1) = -8$ | $1 = 97 - 8(12) = 12(-8) + 97(1)$ |
| 2 | 0 | $12 // 1 = 12$ | — | Arrêt car $r_1 = 0$ |

Le reste est $1$, avec le coefficient $u = -8$.
On réduit modulo 97 : $-8 \equiv -8 + 97 \equiv 89 \pmod{97}$.
**Vérification :** $12 \cdot 89 = 1068 = 11 \cdot 97 + 1 \equiv 1 \pmod{97}$. Donc $12^{-1} \pmod{97} = 89$.

---

## 2. Géométrie des Courbes Elliptiques & Corps Fini $\mathbb{F}_p$

### 2.1. Pourquoi introduire un corps fini $\mathbb{F}_p$ ($p$ premier) ?
Sur les nombres réels $\mathbb{R}$, les calculs souffrent d'imprécisions numériques inacceptables en cryptographie. On restreint donc la géométrie à un ensemble discret fini.

Cependant, la loi de groupe (addition de deux points) repose sur le calcul de la pente d'une sécante ou d'une tangente :
$$\lambda = \frac{y_2 - y_1}{x_2 - x_1} = (y_2 - y_1) \cdot (x_2 - x_1)^{-1}$$
Pour que cette pente soit **toujours calculable** dès que $x_1 \neq x_2$, il est indispensable que **tout élément non nul soit inversible**.
D'après la section 1, cela exige que le module soit premier avec tous les entiers de $1$ à $p-1$. **Le module doit donc impérativement être un nombre premier $p$**.
L'ensemble $\mathbb{Z}/p\mathbb{Z}$ est alors un **corps fini**, noté $\mathbb{F}_p$.

### 2.2. Forme courte de Weierstrass
Une courbe elliptique sur un corps fini $\mathbb{F}_p$ ($p > 3$) est définie par l'équation affine :
$$E(\mathbb{F}_p) : y^2 \equiv x^3 + a x + b \pmod p$$
avec la condition de non-singularité :
$$4 a^3 + 27 b^2 \not\equiv 0 \pmod p$$

Cette condition garantit que le polynôme $x^3 + a x + b$ n'a pas de racine multiple, évitant ainsi tout point singulier (noeud ou rebroussement) où la tangente ne serait pas unique.

### 2.2. Le point à l'infini $\mathcal{O}$ et l'élément opposé
Le groupe $E(\mathbb{F}_p)$ est formé de l'ensemble des points $(x, y) \in \mathbb{F}_p^2$ vérifiant l'équation, auquel on adjoint un point idéal appelé **point à l'infini**, noté $\mathcal{O}$ :
* $\mathcal{O}$ joue le rôle d'**élément neutre** : $P + \mathcal{O} = \mathcal{O} + P = P$.
* Sur $\mathbb{R}$, la courbe est symétrique par rapport à l'axe des abscisses ($y = -y$). Sur $\mathbb{F}_p$, l'opposé de $P(x, y)$ est :
$$-P = (x, p - y) \pmod p$$
car $y + (p - y) = p \equiv 0 \pmod p$. La droite reliant $P$ et $-P$ est une droite verticale rejoignant le point à l'infini : $P + (-P) = \mathcal{O}$.

### 2.3. Formules complètes d'addition et de doublage
Pour additionner deux points $P(x_1, y_1)$ et $Q(x_2, y_2)$ sur $E(\mathbb{F}_p)$ :
1. **Neutre :** Si $P = \mathcal{O}$, retourner $Q$. Si $Q = \mathcal{O}$, retourner $P$.
2. **Opposé :** Si $x_1 = x_2$ et $y_1 + y_2 \equiv 0 \pmod p$, retourner $\mathcal{O}$.
3. **Pente $\lambda$ :**
   * Si $P \neq Q$ (addition sécante) :
     $$\lambda = \frac{y_2 - y_1}{x_2 - x_1} \equiv (y_2 - y_1) \cdot (x_2 - x_1)^{-1} \pmod p$$
   * Si $P = Q$ (doublage tangent) :
     $$\lambda = \frac{3 x_1^2 + a}{2 y_1} \equiv (3 x_1^2 + a) \cdot (2 y_1)^{-1} \pmod p$$
     *(Si $y_1 = 0$, le dénominateur s'annule car $2 y_1 \equiv 0 \pmod p$. Géométriquement, la tangente est une droite verticale : retourner $\mathcal{O}$. Remarque : comme $-P = (x_1, p - 0) = (x_1, 0) = P$, le point est son propre opposé, d'où $2P = \mathcal{O}$ ; $P$ est un point d'ordre 2)*.
4. **Coordonnées du résultat $R(x_3, y_3) = P + Q$ :**
   $$x_3 \equiv \lambda^2 - x_1 - x_2 \pmod p$$
   $$y_3 \equiv \lambda(x_1 - x_3) - y_1 \pmod p$$
   *(En cas de doublage $P = Q$, $x_3 \equiv \lambda^2 - 2x_1 \pmod p$)*.

---

### 2.4. Exemple pas à pas sur la courbe jouet ($p = 97, a = 2, b = 3$)
Considérons le point $P(3, 6)$ sur la courbe $y^2 \equiv x^3 + 2x + 3 \pmod{97}$.

1. **Vérification d'appartenance :**
   $y^2 = 6^2 = 36 \pmod{97}$.
   $x^3 + 2x + 3 = 3^3 + 2(3) + 3 = 27 + 6 + 3 = 36 \pmod{97}$.
   Le point est bien sur la courbe.

2. **Calcul de $2P = P + P$ (doublage) :**
   * $\lambda = (3(3^2) + 2) \cdot (2 \cdot 6)^{-1} \pmod{97} = 29 \cdot 12^{-1} = 29 \cdot 89 \pmod{97} = 2581 \pmod{97} = 59$.
   * $x_3 = (59^2 - 2 \cdot 3) \pmod{97} = (3481 - 6) \pmod{97} = 3475 \pmod{97} = 80$.
   * $y_3 = (59(3 - 80) - 6) \pmod{97} = (59(-77) - 6) = -4549 \pmod{97} = 10$.
   * **Résultat :** $2P = (80, 10)$.

3. **Calcul de $3P = 2P + P = (80, 10) + (3, 6)$ (addition générale) :**
   * $P \neq Q$ car $(80, 10) \neq (3, 6)$ et $x_1 \neq x_2$.
   * $\lambda = \frac{6 - 10}{3 - 80} = \frac{-4}{-77} = \frac{4}{77} \pmod{97}$.
   * Euclide étendu pour $77^{-1} \pmod{97}$ donne $63$ (car $77 \cdot 63 = 4851 = 50 \cdot 97 + 1 \equiv 1$).
   * $\lambda = 4 \cdot 63 \pmod{97} = 252 \pmod{97} = 58$.
   * $x_3 = (58^2 - 80 - 3) \pmod{97} = (3364 - 83) \pmod{97} = 3281 \pmod{97} = 80$.
   * $y_3 = (58(80 - 80) - 10) \pmod{97} = -10 \pmod{97} = 87$.
   * **Résultat :** $3P = (80, 87)$.

4. **Ordre du point $P$ :**
   On observe que $3P = (80, 87) = (80, 97 - 10) = -(2P)$.
   Par conséquent : $3P + 2P = 5P = \mathcal{O}$.
   Le point $P(3, 6)$ est d'**ordre 5** (il n'engendre que 5 points : $\{\mathcal{O}, P, 2P, 3P, 4P\}$).
   Pour tester la multiplication scalaire sur des valeurs variées de $k$, on utilise plutôt $G_{\text{toy}} = (0, 10)$, qui est d'ordre 50.

---

## 3. Multiplication Scalaire & Algorithme Double-and-Add

### 3.1. Définition et Problème du Logarithme Discret (ECDLP)
La multiplication d'un point $P$ par un scalaire $k \ge 0$ est définie par l'addition répétée :
$$k \cdot P = \underbrace{P + P + \dots + P}_{k \text{ termes}} \quad \text{avec} \quad 0 \cdot P = \mathcal{O}$$

* **Sens facile :** Calculer $Q = k \cdot P$ prend un temps logarithmique $\mathcal{O}(\log_2 k)$ grâce à l'algorithme *Double-and-Add*.
* **Sens difficile :** Retrouver $d$ sachant $P$ et $Q = d \cdot P$ (ECDLP). Pour une courbe de 256 bits (`secp256k1`), la meilleure attaque générique (Pollard-$\rho$) nécessite $\mathcal{O}(\sqrt{n}) \approx 2^{128}$ opérations, ce qui est inviolable en pratique.

### 3.2. Algorithme Double-and-Add (LSB-first)
Soit la décomposition binaire de $k$ : $k = \sum_{i=0}^m b_i 2^i$ avec $b_i \in \{0, 1\}$.
```python
def scalar_mult(self, k: int, P: Point) -> Point:
    if k == 0 or P.is_infinity:
        return Point.infinity()
    result = Point.infinity()
    current = P
    while k > 0:
        if k & 1:  # bit actif : addition
            result = self.add(result, current)
        current = self.add(current, current)  # doublage
        k >>= 1
    return result
```

#### Déroulement pas à pas sur $13 \cdot P$ ($13 = 1101_2$) :
| Étape $i$ | Bit $b_i$ | `current` ($2^i P$) | Action sur `result` | `result` cumulé |
|---|---|---|---|---|
| 0 | 1 | $P$ | Addition | $\mathcal{O} + P = P$ |
| 1 | 0 | $2P$ | Aucune | $P$ |
| 2 | 1 | $4P$ | Addition | $P + 4P = 5P$ |
| 3 | 1 | $8P$ | Addition | $5P + 8P = 13P$ |

Au total : 3 additions et 4 doublages (7 opérations sur points), contre 12 additions en version naïve. Pour $k \approx 2^{256}$, Double-and-Add effectue $\le 256$ doublages et $\le 256$ additions, contre $2^{256} \approx 10^{77}$ opérations en naïf.

---

## 4. La Distinction Cruciale : $\mathbb{F}_p$ (Géométrie) vs $\mathbb{Z}_n$ (Scalaires)

La distinction entre le corps fini $\mathbb{F}_p$ et l'espace des scalaires $\mathbb{Z}_n$ (souvent noté $\mathbb{Z}/n\mathbb{Z}$) est fondamentale : elle sépare l'espace géométrique où vivent les points de la courbe de l'espace algébrique où vivent les scalaires (clés privées, nonces et multiplicateurs).

### 4.1. L'espace géométrique : le corps fini $\mathbb{F}_p$
$\mathbb{F}_p$ est un **corps fini** où $p$ est un grand nombre premier.
* **Ce qui s'y trouve :** Les coordonnées $(x, y)$ des points de la courbe elliptique, ainsi que les coefficients $a$ et $b$ de l'équation de Weierstrass $y^2 \equiv x^3 + a x + b \pmod p$.
* **Rôle :** Il définit le support géométrique. Toutes les opérations de la loi de groupe (addition de deux points, doublage d'un point, calcul de la pente $\lambda$) effectuent leurs additions, soustractions, multiplications et inversions **exclusivement modulo $p$**.
* **Ordre de grandeur :** Pour une sécurité de 128 bits (courbes standardisées secp256k1 ou NIST P-256), $p$ est un nombre premier d'environ 256 bits (ex. $p = 2^{256} - 2^{32} - 977$).

### 4.2. L'espace des scalaires et des clés : $\mathbb{Z}_n$
$\mathbb{Z}_n$ (ou $\mathbb{Z}/n\mathbb{Z}$) est l'espace où vivent les **scalaires** agissant sur le groupe par multiplication scalaire $Q = k \cdot P$.
* **Ce qui s'y trouve :** Les clés privées $d$, les nonces éphémères $k$, les empreintes hachées $z = H(m) \pmod n$, ainsi que les composantes de signature $(r, s)$.
* **D'où vient $n$ ?** D'après le **théorème de Hasse**, le nombre total de points sur la courbe, noté $\#E(\mathbb{F}_p)$, est proche de $p$ :
  $$| \#E(\mathbb{F}_p) - (p + 1) | \le 2 \sqrt{p}$$
  Ce nombre total n'est généralement **pas** premier. Pour éliminer les failles exploitables par l'algorithme de Pohlig-Hellman sur des sous-groupes de petits ordres, on choisit un point générateur $G$ dont l'ordre $n$ est un **grand nombre premier**, relié au cardinal total par le cofacteur $h$ :
  $$\#E(\mathbb{F}_p) = h \cdot n$$
  Sur secp256k1 et P-256, le cofacteur vaut $h = 1$ (la courbe est d'ordre premier).
* **Opérations :** Puisque $n$ est premier, $\mathbb{Z}_n$ forme lui aussi un corps fini ($\mathbb{F}_n$). On y effectue des additions, multiplications mais également des **inversions modulo $n$** (indispensables au calcul de signature $s = k^{-1}(z + r d) \pmod n$ et à la vérification $w = s^{-1} \pmod n$).

### 4.3. La passerelle entre les deux mondes : la projection $x_1 \pmod n$
Dans le protocole ECDSA, le point éphémère $(x_1, y_1) = k \cdot G$ vit sur la courbe dans $\mathbb{F}_p^2$ : son abscisse $x_1$ est un entier de l'intervalle $[0, p-1]$. Or, les calculs de signature s'effectuent dans le groupe des scalaires modulo $n$ (l'ordre premier du sous-groupe engendré par $G$). Comme $p \neq n$ (sur secp256k1, $p > n$), on réduit l'abscisse entière modulo $n$ pour obtenir un scalaire $r \in \mathbb{Z}_n^*$ :
$$r = x_1 \pmod n$$
C'est l'unique étape de l'algorithme où l'on effectue une passerelle entre l'espace géométrique et l'espace des scalaires.

> **⚠️ Règle absolue d'implémentation (SAÉ) :**
> * **Ne jamais** calculer une coordonnée de point $(x, y)$ ou une pente $\lambda$ modulo $n$.
> * **Ne jamais** réduire une clé privée $d$, un nonce $k$, ou une signature $(r, s)$ modulo $p$.

### 4.4. Tableau récapitulatif des grandeurs manipulées

| Grandeur | Nature / Rôle | Espace | Modulo à appliquer |
|---|---|---|---|
| Coordonnées $x, y$ d'un point | Position géométrique sur la courbe | $\mathbb{F}_p$ | **Modulo $p$** ($p = 2^{256} - 2^{32} - 977$) |
| Pente de droite $\lambda$ | Opération géométrique d'addition | $\mathbb{F}_p$ | **Modulo $p$** |
| Clé privée $d$ | Scalaire secret multiplicateur | $\mathbb{Z}_n^*$ | **Modulo $n$** (ordre premier du sous-groupe) |
| Nonce aléatoire $k$ | Scalaire éphémère de signature | $\mathbb{Z}_n^*$ | **Modulo $n$** |
| Inverse $k^{-1}$ | Inverse du nonce pour signer | $\mathbb{Z}_n^*$ | **Modulo $n$** (via Euclide étendu) |
| Condensat haché $z$ | Empreinte $H(m)$ réduite | $\mathbb{Z}_n$ | **Modulo $n$** (`int.from_bytes(...) % n`) |
| Composante $r$ | Projection de l'abscisse : $x_1 \pmod n$ | $\mathbb{Z}_n^*$ | **Modulo $n$** (passerelle géométrie $\to$ scalaires) |
| Composante $s$ | Preuve de signature | $\mathbb{Z}_n^*$ | **Modulo $n$** |
| Inverse $s^{-1}$ | Inverse pour vérification $w = s^{-1}$ | $\mathbb{Z}_n^*$ | **Modulo $n$** |
| Scalaires $u_1, u_2$ | Coefficients de reconstruction | $\mathbb{Z}_n$ | **Modulo $n$** |

**Règle d'or :** Tout ce qui touche à la **géométrie des points** ($x, y, \lambda$) se calcule modulo $p$. Tout ce qui touche aux **scalaires et signatures** ($d, k, z, r, s, u_1, u_2$) se calcule modulo $n$.

---

## 5. Preuve Formelle de Correction d'ECDSA

### 5.1. Algorithmes
* **Signature de $m$ avec $d$ :**
  1. $z = H(m) \pmod n$
  2. $k \xleftarrow{\$} [1, n-1]$
  3. $(x_1, y_1) = k \cdot G$
  4. $r = x_1 \pmod n$ (recommencer si $r = 0$)
  5. $s = k^{-1} (z + r \cdot d) \pmod n$ (recommencer si $s = 0$)
  6. Retourner $(r, s)$
* **Vérification avec $Q = d \cdot G$ :**
  1. Rejeter si $r, s \notin [1, n-1]$
  2. $w = s^{-1} \pmod n$
  3. $u_1 = z \cdot w \pmod n$, $u_2 = r \cdot w \pmod n$
  4. Calculer le point $(x_1, y_1) = u_1 \cdot G + u_2 \cdot Q$
  5. Valide si et seulement si $r \equiv x_1 \pmod n$.

### 5.2. Démonstration de validité
Partons du point calculé lors de la vérification :
$$R = u_1 \cdot G + u_2 \cdot Q$$

Comme $Q = d \cdot G$ :
$$R = u_1 \cdot G + u_2 (d \cdot G) = (u_1 + u_2 \cdot d) \cdot G$$

Remplaçons $u_1$ et $u_2$ par leurs expressions avec $w = s^{-1} \pmod n$ :
$$u_1 + u_2 \cdot d \equiv z \cdot s^{-1} + r \cdot s^{-1} \cdot d \equiv s^{-1}(z + r \cdot d) \pmod n$$

Or, par définition de la signature, $s \equiv k^{-1}(z + r \cdot d) \pmod n$.
En inversant modulo $n$ :
$$s^{-1} \equiv \left[k^{-1}(z + r \cdot d)\right]^{-1} \equiv k \cdot (z + r \cdot d)^{-1} \pmod n$$

En réinjectant :
$$u_1 + u_2 \cdot d \equiv \left[k \cdot (z + r \cdot d)^{-1}\right] \cdot (z + r \cdot d) \equiv k \pmod n$$

Puisque le scalaire vaut $k \pmod n$ et que $G$ est d'ordre $n$ ($n \cdot G = \mathcal{O}$) :
$$R = k \cdot G = (x_1, y_1)$$

L'abscisse de $R$ est donc exactement $x_1$, d'où :
$$x_1 \pmod n = r$$
La signature honnête est donc **toujours acceptée**.

### 5.3. Propriété remarquable : Malléabilité d'ECDSA
Si $(r, s)$ est une signature valide d'un message $m$ pour la clé publique $Q$, alors la signature $(r, s') = (r, n - s)$ est également valide pour le même message et la même clé publique !

**Démonstration :**
Dans $\mathbb{Z}_n$, on a $s' \equiv -s \pmod n$, ce qui implique $(s')^{-1} \equiv -s^{-1} \pmod n$.
Lors de la vérification avec $(r, s')$ :
$$u'_1 \equiv -u_1 \pmod n \quad \text{et} \quad u'_2 \equiv -u_2 \pmod n$$
Le point reconstruit devient :
$$R' = u'_1 \cdot G + u'_2 \cdot Q = -(u_1 \cdot G + u_2 \cdot Q) = -R$$
Or, si $R = (x_1, y_1)$, alors $-R = (x_1, p - y_1)$. L'abscisse de $-R$ est **identique** à celle de $R$ ($x'_1 = x_1$). Par conséquent :
$$x'_1 \pmod n = x_1 \pmod n = r$$
La signature $(r, n - s)$ est donc parfaitement acceptée.

*Conséquence pratique :* Un tiers observant une transaction signée sur un réseau décentralisé peut la modifier en $(r, n - s)$ sans en altérer la validité, modifiant ainsi son identifiant de transaction (faille de malléabilité). Pour pallier cela, les standards modernes (ex. Bitcoin BIP 62 / BIP 146) imposent la forme canonique dite de *low-s* : $s \le (n - 1) / 2$.

---

## 6. Dérivation de l'Attaque du Nonce Répété (Faille Sony PS3)

Supposons qu'un signataire réutilise le **même nonce $k$** pour signer deux messages distincts $m_1$ et $m_2$ ($z_1 \neq z_2$).

### Étape 1 : Détection de la réutilisation
Puisque $(x_1, y_1) = k \cdot G$, l'abscisse est identique dans les deux signatures :
$$r_1 = x_1 \pmod n \quad \text{et} \quad r_2 = x_1 \pmod n \implies r_1 = r_2 = r$$
L'égalité publique $r_1 = r_2$ trahit immédiatement la réutilisation de $k$.

### Étape 2 : Recouvrement du nonce secret $k$
Les équations de signature s'écrivent :
$$s_1 \equiv k^{-1}(z_1 + r \cdot d) \pmod n \quad \text{et} \quad s_2 \equiv k^{-1}(z_2 + r \cdot d) \pmod n$$

En soustrayant membre à membre :
$$s_1 - s_2 \equiv k^{-1}(z_1 + r \cdot d) - k^{-1}(z_2 + r \cdot d) \equiv k^{-1}(z_1 - z_2) \pmod n$$

On multiplie par $k$ et par $(s_1 - s_2)^{-1}$ :
$$k \equiv (z_1 - z_2) \cdot (s_1 - s_2)^{-1} \pmod n$$
Le nonce éphémère $k$ est entièrement recalculé à partir de valeurs publiques ($z_1, z_2, s_1, s_2$).

**Inversibilité garantie de $(s_1 - s_2)$ modulo $n$ :**
Comme $z_1 \not\equiv z_2 \pmod n$ (messages distincts sans collision SHA-256), on a nécessairement $s_1 \not\equiv s_2 \pmod n$. Comme $n$ est premier, $\text{pgcd}(s_1 - s_2, n) = 1$, ce qui garantit que l'inverse $(s_1 - s_2)^{-1} \pmod n$ existe toujours et se calcule par l'algorithme d'Euclide étendu.

### Étape 3 : Extraction de la clé privée secrète $d$
Une fois $k$ connu, on reprend l'équation de $s_1$ :
$$s_1 \equiv k^{-1}(z_1 + r \cdot d) \implies k \cdot s_1 \equiv z_1 + r \cdot d \pmod n$$
On isole $r \cdot d$ :
$$r \cdot d \equiv k \cdot s_1 - z_1 \pmod n$$
Puis on multiplie par $r^{-1} \pmod n$ :
$$d \equiv (k \cdot s_1 - z_1) \cdot r^{-1} \pmod n$$
La clé secrète $d$ est compromise : l'attaquant peut désormais signer n'importe quel message à la place de la victime.

---

## 7. Structure Recommandée pour votre Feuille Manuscrite Recto-Verso

Chaque étudiant est autorisé à disposer d'**une feuille A4 manuscrite recto-verso personnelle** (écrite de sa main, pas de photocopie/impression) :

* **Recto (Arithmétique & Géométrie) :**
  1. Tableau type de l'algorithme d'Euclide étendu avec formule $a u + b v = 1$.
  2. Formules d'addition et de doublage : calcul de $\lambda$, $x_3$, $y_3$, et traitement des cas particuliers ($\mathcal{O}$, opposé).
  3. Algorithme Double-and-Add avec exemple binaire court ($13 \cdot P$).
* **Verso (Cryptographie & Preuves) :**
  1. Tableau récapitulatif $\mathbb{F}_p$ (coordonnées) vs $\mathbb{Z}_n$ (scalaires).
  2. Preuve d'ECDSA en 4 lignes : $R = (u_1 + u_2 d)G = s^{-1}(z + r d)G = k G$.
  3. Les 3 équations de l'attaque du nonce : $r_1 = r_2$, expression de $k$, expression de $d$.
