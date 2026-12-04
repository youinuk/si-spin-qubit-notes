---
title: "밸리 상태는 언제 이동을 따라가는가"
lang: ko-KR
footer: "실리콘 양자점과 스핀 큐비트  /  9장"
---

# 9장. 밸리 상태는 언제 이동을 따라가는가

8장 그림 8.4에서 본 두 경로는 출발점 $A$부터 도착점 $B$까지 모든 위치에서 밸리 준위 간격 $E_{\mathrm{VS}}(X)$가 완벽히 같다. 다른 점은 단 하나, 한 경로에서는 복소 결합의 위상 $\phi_v$가 내내 $0^\circ$로 고정되어 있고, 다른 경로에서는 원점 위를 스쳐 지나며 $\phi_v$가 $152^\circ$나 돌아간다는 것이다. 두 경우 모두 출발점의 밸리 바닥 상태 $|g(A)\rangle$에서 출발한다면, 도착점에서 들뜬 상태 $|e(B)\rangle$로 튕겨 나올 확률(valley excitation, 또는 valley leakage)도 같을까?

한 경로에서는 바닥 상태로 남고, 다른 경로에서는 통과 시간에 따라 들뜬 상태가 나올 수 있다. 각 위치의 해밀토니안이 정하는 순간 바닥 상태 $|g(X)\rangle$와, 슈뢰딩거 방정식에 따라 실제로 변하는 상태 $|\psi(t)\rangle$를 따로 그려 보면 이유가 보인다. 이 장에서는 스핀과 높은 궤도를 제외한 밸리 2준위 모형을 쓴다.

## 9.1 에너지가 바뀌어도 상태가 그대로일 수 있다 — 가환성과 고유기저 {#sec-commutativity}

7장과 같은 순서의 고정 bare-valley 기저 $\{|+z\rangle, |-z\rangle\}$에서 복소 결합을 크기 $\rho(t) = |\Delta_{\mathrm{int}}(t)| = E_{\mathrm{VS}}(t)/2$와 위상 $\phi_v(t)$로 나누어 쓰면, 시간 의존 밸리 해밀토니안은 다음과 같다.

$$
H_v(t) = \rho(t)\bigl[\cos\phi_v(t)\,\tau_x - \sin\phi_v(t)\,\tau_y\bigr].
$$

어느 순간이든 두 고유에너지의 간격은 항상 $2\rho(t) = E_{\mathrm{VS}}(t)$다. 이제 **위상은 상수 $\phi_v(t) = \phi_0$로 고정되어 있고 크기 $\rho(t)$만 변하는 경우**를 생각해 보자(예: 8장 그림 8.4의 청록색 경로, $\phi_0 = 0$). 그러면 모든 시각에 같은 행렬 $\cos\phi_0\,\tau_x-\sin\phi_0\,\tau_y$에 크기 $\rho(t)$만 곱해진다. 청록색 경로에서는 이 고정 행렬이 $\tau_x$다. 서로 다른 두 시각 $t_1, t_2$의 해밀토니안을 어느 순서로 곱해도 결과가 같으므로 두 행렬은 **가환(commute)**한다.

$$
\phi_v(t) = \phi_0 \quad\Longrightarrow\quad \bigl[H_v(t_1),\, H_v(t_2)\bigr] = 0 .
$$

**자주 생기는 오개념 점검: 해밀토니안이 가환하면 에너지가 보존되는 것인가, 기저 축이 고정되는 것인가?**
두 조건을 반드시 구별해야 한다.

- **에너지 기댓값.** 닫힌 계의 슈뢰딩거 진화에서는 $d\langle H\rangle/dt=\langle\partial_t H\rangle$이다. 따라서 시간에 무관한 $H$는 에너지 보존을 보장한다. 이 예에서 바닥 상태로 출발하면 $\langle H_v\rangle=-\rho(t)$이므로 크기가 변하는 동안 에너지도 변한다.
- **공통 기저.** 모든 시각의 에르미트 행렬이 쌍마다 가환하면 동시에 대각화할 수 있다. 공통 고유기저에서 각 성분의 점유율은 일정하고 위상이 쌓인다. 축 위의 두 상태 중 어느 쪽이 에너지상 아래인지는 별도로 확인한다.

그림 9.1(a)의 블로흐 구를 보자. 위상 $\phi_v = \phi_0$가 고정되어 있으면, 유효 장 화살표 $\mathbf h_v(t)$는 한 치도 회전하지 않고 오직 길이 $\rho(t)$만 줄었다 늘었다 한다. 예를 들어 결합이 $5\,\mu\mathrm{eV}$에서 $1\,\mu\mathrm{eV}$로 줄면 바닥 상태 에너지는 $-5\,\mu\mathrm{eV}$에서 $-1\,\mu\mathrm{eV}$로 변하지만, 바닥 고유상태 자체는 내내 $|g\rangle = \frac{1}{\sqrt 2}(|+z\rangle - e^{-i\phi_0}|-z\rangle)$로 고정되어 있다. 따라서 처음에 $|g\rangle$에 준비한 전자는 매 순간 정확한 바닥 고유상태로 남아 전체 동역학 위상만 쌓일 뿐, 들뜬 상태 $|e\rangle$로 넘어갈 경로가 원천 차단된다.

위상이 고정된 경로에서 $E_{\mathrm{VS}}>0$이면 바닥 상태의 점유율은 정확히 1이다. 결합이 복소평면 원점을 **통과해 부호를 바꾸는** 경우도 구별해 보자. 예를 들어 $H_v=a(t)\tau_x$에서 $a(t)$가 양수에서 음수로 바뀌면, 고정 기저의 점유율은 여전히 같지만 같은 고유벡터의 에너지 순위가 바뀐다. 정확히 $\Delta_{\mathrm{int}}=0$인 순간에는 바닥과 들뜬 상태를 구별할 수 없다.

**예제 9.1 (교환자로 확인하는 고정 위상과 변하는 위상).** **(a)** 시각 $t_1$에 $\Delta_1 = 5\,\mu\mathrm{eV}$, 시각 $t_2$에 $\Delta_2 = 1\,\mu\mathrm{eV}$라면(고정 위상 $\phi_v = 0^\circ$):
$$
H_v(t_1) = 5\tau_x\,\mu\mathrm{eV},\quad H_v(t_2) = \tau_x\,\mu\mathrm{eV}
\implies [H_v(t_1), H_v(t_2)] =0.
$$

**(b)** 반면 시각 $t_1$에 $\Delta_1 = 5\,\mu\mathrm{eV}$($\phi_v=0^\circ$), 시각 $t_2$에 $\Delta_2 = 5i\,\mu\mathrm{eV}$($\phi_v=90^\circ$)라면:
$$
H_v(t_1) = 5\tau_x\,\mu\mathrm{eV},\quad H_v(t_2) = -5\tau_y\,\mu\mathrm{eV}
\implies [H_v(t_1), H_v(t_2)] = -50i\,\tau_z\,(\mu\mathrm{eV})^2 \neq 0.
$$
크기는 $5\,\mu\mathrm{eV}$로 똑같은데도 위상이 달라지자 교환자가 0이 아니며, 이는 두 시각의 고유기저 축이 서로 회전했음을 뜻한다.

## 9.2 세차 운동과 비단열 동결 — 스핀과 밸리의 단열 정리 {#sec-precession-intuition}

밸리 해밀토니안을 $H_v=\mathbf h_v\cdot\boldsymbol\tau$로 쓰면, 상태의 블로흐 벡터는 고정된 $\mathbf h_v$ 주위로 $\omega_v=2|\mathbf h_v|/\hbar=E_{\mathrm{VS}}/\hbar$의 각진동수로 세차한다. 바닥 상태의 블로흐 벡터는 $-\mathbf h_v$ 방향이다. 정확히 이 방향을 가리키고 축도 고정되어 있으면 방향이 그대로다. 스핀에서도 $E_Z/\hbar$를 라모어 각진동수로 쓰면 같은 기하학이 나타난다.

- **단열 극한.** 같은 매끄러운 경로를 충분히 느리게 지나고 도중에 간격이 닫히지 않으면, 바닥 상태에서 출발한 상태는 순간 바닥 상태를 가깝게 따라간다. 축이 도는 동안 실제 상태는 순간 축에서 조금 어긋날 수 있다.
- **급격한 변화 극한.** 통과 구간이 너무 짧아 $\int \|H_v(t)\|\,dt/\hbar$가 작으면, 실제 상태는 고정 기저에서 출발 방향에 가깝게 남는다. 그런데 순간 바닥 상태의 방향은 결합 위상이 바뀌는 만큼 움직인다. 예를 들어 처음 바닥 상태가 서쪽이고 도착 바닥 상태가 동쪽이면, 서쪽에 남은 실제 상태는 새 들뜬 상태에 가깝다.

작은 간격은 이런 어긋남을 키울 수 있다. 최종 여기 확률은 축이 **얼마나, 어떻게, 얼마나 오랫동안** 변하는지에 달려 있다. 위상이 변하지 않는 9.1절에서는 간격만 작아져도 전이가 생기지 않는다.

![**그림 9.1.** 밸리 블로흐 구에서 본 세 가지 경우. (a) 위상이 고정되면 기준 축의 길이만 변한다. (b) 단열 극한에서는 상태가 회전하는 순간 바닥 상태를 따라간다. 화살표는 고유상태 방향의 변화를 나타낸다. (c) 급격한 변화의 극한에서 바닥 상태 방향이 $180^\circ$ 바뀌는 예다. 실제 상태가 처음 방향에 남으므로 새 들뜬 상태와 겹친다.](figures/commuting-vs-rotating.png){#fig-commuting-vs-rotating}

## 9.3 밸리 고유벡터의 회전 속도 유도 {#sec-nonadiabatic-coupling}

이제 방금 본 기하학적 직관을 수식으로 정확히 옮겨 보자. 서로 수직인 두 단위벡터 $|g(t)\rangle$와 $|e(t)\rangle$가 시간에 따라 회전한다고 생각하자. 짧은 시간 $dt$ 뒤의 바닥 상태 $|g(t+dt)\rangle$를 현재 들뜬 상태 $\langle e(t)|$에 투영하면 다음과 같다.

$$
\langle e(t) \mid g(t+dt)\rangle
= \langle e(t) \mid \bigl(|g(t)\rangle + dt\,|\dot g(t)\rangle + O(dt^2)\bigr)
= dt\,\langle e(t) \mid \dot g(t)\rangle + O(dt^2).
$$

같은 시각에는 직교성 $\langle e(t)\mid g(t)\rangle=0$이 성립한다. 따라서 $\langle e\mid\dot g\rangle$는 **한 순간 뒤의 바닥 상태가 현재 들뜬 상태 방향으로 얼마나 달라졌는지**를 나타내는 복소 진폭의 변화율이다. 단위는 $\mathrm{s}^{-1}$이다. 그 복소 위상은 각 고유벡터의 위상 규약에 의존하며, 크기는 그 규약에 무관하다.

(참고: 복소 상태 벡터는 길이가 1이어도 전체 위상 변화 때문에 자기 자신 방향의 순허수 미분 성분 $\langle g|\dot g\rangle$을 가질 수 있지만, $\langle e|g\rangle = 0$이므로 들뜬 상태 방향에 투영할 때는 그 성분이 깔끔히 사라지고 순수한 회전 성분만 남는다.)

### 고유상태를 미분해 계산하기

7.5절에서 구한 순간 고유상태를 고정 bare-valley 기저로 쓰면 다음과 같다.

$$
|g(t)\rangle = \frac{1}{\sqrt 2}\bigl(|+z\rangle - e^{-i\phi_v(t)}|-z\rangle\bigr),
\qquad
|e(t)\rangle = \frac{1}{\sqrt 2}\bigl(|+z\rangle + e^{-i\phi_v(t)}|-z\rangle\bigr).
$$

여기서 $\phi_v$는 복소 결합의 위상이다. $|+z\rangle$의 계수를 기준으로 보면, $|-z\rangle$의 상대위상은 바닥 상태에서 $\pi-\phi_v$, 들뜬 상태에서 $-\phi_v$다. 아래 미분에서는 이 위상 규약을 그대로 사용한다.

1. **시간 미분:** 고정 기저 $|+z\rangle, |-z\rangle$는 시간에 무관한 상수이므로 위상 인자만 미분된다.
$$
|\partial_t g(t)\rangle = \frac{1}{\sqrt 2}\bigl(0 + i\dot\phi_v(t)\,e^{-i\phi_v(t)}|-z\rangle\bigr).
$$
2. **브라 $\langle e(t)| = \frac{1}{\sqrt 2}(\langle +z| + e^{+i\phi_v(t)}\langle -z|)$와 내적:** 직교성 $\langle +z|-z\rangle = 0$, $\langle -z|-z\rangle = 1$을 적용하면 위상 인자 $e^{+i\phi_v}e^{-i\phi_v} = 1$이 완벽히 상쇄된다.
$$
\langle e(t) \mid \partial_t g(t)\rangle
= \frac{1}{2}\bigl(0 + e^{+i\phi_v(t)}\cdot i\dot\phi_v(t)\,e^{-i\phi_v(t)}\bigr)
= \frac{i\dot\phi_v(t)}{2}.
$$
3. **절댓값:**
$$
\boxed{\bigl|\langle e(t) \mid \partial_t g(t)\rangle\bigr| = \frac{|\dot\phi_v(t)|}{2}.}
$$

$\Delta_{\mathrm{int}}\ne 0$이고 위상을 연속적으로 고른 구간에서 위상 회전율 $\dot\phi_v(t)$는 복소 결합 $\Delta_{\mathrm{int}}(t) = \rho e^{i\phi_v}$의 시간 미분 $\Delta_{\mathrm{int}}^*\dot\Delta_{\mathrm{int}} = \rho\dot\rho + i\rho^2\dot\phi_v$에서 허수부를 뽑아 바로 구할 수 있다. 특히 양자점이 1차원 직선 경로 $X(t)$를 속도 $v(t) = \dot X(t)$로 이동할 때는 연쇄 법칙(chain rule)이 성립한다.

$$
\dot\phi_v(t) = \frac{\operatorname{Im}\bigl(\Delta_{\mathrm{int}}^*\,\dot\Delta_{\mathrm{int}}\bigr)}{|\Delta_{\mathrm{int}}|^2},
\qquad
\dot\Delta_{\mathrm{int}}(t) = v(t)\,\partial_X\Delta_{\mathrm{int}}(X).
$$

같은 공간 무질서 지형($\partial_X\Delta_{\mathrm{int}}$ 고정)을 **이동 속도 $v$를 2배 높여 지나가면 $\dot\Delta_{\mathrm{int}}$와 같은 위치에서 평가한 위상 회전율 $\dot\phi_v$도 2배가 된다.**

## 9.4 이동 기저의 해밀토니안과 기저 변환항 {#sec-rotating-frame}

같은 상태를 고정 기저의 성분으로 적을 수도 있고, 매 순간의 $|e(t)\rangle$, $|g(t)\rangle$에 대한 성분으로 적을 수도 있다. 두 번째 방법에서는 기저의 변화까지 함께 미분한다. 1부 2장의 구동 회전계와 여기서 쓰는 이동 기저에는 모두 $-i\hbar U^\dagger\dot U$가 생긴다. 그 장의 $U$는 구동 주파수에 맞춰 스핀 축 주위로 회전하고, 여기의 $U$는 $X(t)$에 따라 바뀌는 순간 밸리 고유벡터를 열로 갖는다.

- **방법 1 — 고정 bare-valley 기저 $\{|+z\rangle, |-z\rangle\}$ (정지 좌표계):** 기저 축이 움직이지 않으므로 실제 물리적 해밀토니안 $H_v(t)$만으로 슈뢰딩거 방정식을 그대로 푼다.
$$
i\hbar\,\partial_t|\psi(t)\rangle = H_v(X(t))\,|\psi(t)\rangle .
$$
도착 시각 $t_f$에서의 들뜬 상태 확률은 최종 상태를 그 위치의 들뜬 상태에 투영한 $P_e = |\langle e(t_f)\mid\psi(t_f)\rangle|^2$다.

- **방법 2 · 순간 고유기저(instantaneous eigenbasis) $\{|e(t)\rangle,|g(t)\rangle\}$.** 매 순간의 고유상태에 대한 계수를 푼다. 기저 자체의 시간 변화가 $-i\hbar U^\dagger\dot U$로 들어간다.

### 곱의 미분법으로 기저 변환 유도하기

순간 고유상태를 두 열로 묶은 유니터리 변환 행렬을 $U(t) = \bigl(|e(t)\rangle,\; |g(t)\rangle\bigr)$라 하고, 회전 좌표계에서의 계수 벡터를 $\mathbf c(t) = (c_e(t),\, c_g(t))^{\mathsf T}$라 두면 $|\psi(t)\rangle = U(t)\mathbf c(t)$다.

1. 고정 기저의 슈뢰딩거 방정식 좌변에 $|\psi\rangle = U\mathbf c$를 대입해 곱의 미분법을 적용한다.
$$
i\hbar\,\partial_t(U\mathbf c) = i\hbar\dot U\mathbf c + i\hbar U\dot{\mathbf c} = H_v U\mathbf c .
$$
2. 첫째 항 $i\hbar\dot U\mathbf c$를 우변으로 넘긴다.
$$
i\hbar U\dot{\mathbf c} = (H_v U - i\hbar\dot U)\mathbf c .
$$
3. 양변 왼쪽에 $U^\dagger$를 곱하고 유니터리 성질 $U^\dagger U = I$를 적용한다.
$$
i\hbar\,\dot{\mathbf c}(t) = \underbrace{\bigl(U^\dagger H_v U - i\hbar U^\dagger\dot U\bigr)}_{H_{\mathrm{inst}}(t)}\,\mathbf c(t).
$$

이제 $H_{\mathrm{inst}}(t)$의 두 항을 하나씩 살펴보자.

- 첫째 항 $U^\dagger H_v U$는 대각 행렬 $\operatorname{diag}(+\rho, -\rho)$다.
- 둘째 항 $-i\hbar U^\dagger\dot U$의 비대각 $(e,g)$ 원소는 9.3절에서 구한 내적 $\langle e|\dot g\rangle = i\dot\phi_v/2$에 $-i\hbar$를 곱한 값이다.
$$
\bigl(-i\hbar U^\dagger\dot U\bigr)_{eg}
= -i\hbar\langle e(t)\mid\dot g(t)\rangle
= -i\hbar\left(\frac{i\dot\phi_v}{2}\right)
= +\frac{\hbar\dot\phi_v}{2}.
$$
같은 방식으로 대각 원소 $-i\hbar\langle e|\dot e\rangle = -i\hbar\langle g|\dot g\rangle = -\hbar\dot\phi_v/2$까지 구해 합치면 전체 행렬은 다음과 같다.

$$
H_{\mathrm{inst}}(t)
= \begin{pmatrix} +E_{\mathrm{VS}}/2 & 0 \\ 0 & -E_{\mathrm{VS}}/2 \end{pmatrix}
+ \frac{\hbar\dot\phi_v}{2}\begin{pmatrix} -1 & +1 \\ +1 & -1 \end{pmatrix}.
$$

(공통 대각 이동 $-\frac{\hbar\dot\phi_v}{2}I$는 전역 위상만 바꾸므로 점유 확률에 영향이 없다.)

### 왜 '비대각 결합 / 대각 에너지 간격'의 비율이 단열성 척도 $\eta_v$인가?

위 $H_{\mathrm{inst}}(t)$ 행렬에서 공통 대각 이동을 빼고 핵심 구조만 펼쳐 보면 두 항의 힘겨루기가 한눈에 들어온다.

$$
H_{\mathrm{inst}}^{\mathrm{eff}}(t) =
\begin{pmatrix}
+E_{\mathrm{VS}}(t)/2 & +\hbar\dot\phi_v(t)/2 \\
+\hbar\dot\phi_v(t)/2 & -E_{\mathrm{VS}}(t)/2
\end{pmatrix}.
$$

대각 간격 $E_{\mathrm{VS}}$는 두 성분 사이에 상대위상을 쌓고, 비대각 원소 $V=\hbar\dot\phi_v/2$는 순간 기저에서 두 계수를 연결한다. 한 순간의 행렬을 고정해 생각하면, $|V|\ll E_{\mathrm{VS}}$일 때 대각 기저에서의 혼합 진폭은 1차 섭동론에서 $|V|/E_{\mathrm{VS}}$ 정도다. 그래서 다음 비율로 기저 회전과 준위 간격을 비교한다. [1, 2]

$$
\boxed{
\eta_v(t)=\frac{|V(t)|}{E_{\mathrm{VS}}(t)}
=\frac{\hbar|\dot\phi_v(t)|}{2E_{\mathrm{VS}}(t)}
=\frac{|\dot\phi_v(t)|}{2\omega_v(t)}.
}
$$

작은 $\eta_v$는 그 순간의 회전 결합이 약하다는 뜻이다. $\eta_v$가 1에 가까우면 그 구간의 진화를 자세히 볼 필요가 있다. **이 기준만으로 전체 경로의 단열 추종이나 최종 여기 확률을 보장할 수는 없다.** 서로 다른 시각에 쌓인 진폭이 보강되거나 상쇄될 수 있기 때문이다. 바로 다음 절에서 같은 경로를 적분해 확인한다. [2]

### 기저 변환항은 어디에 넣는가

$-i\hbar U^\dagger\dot U$는 자연계에 새로 추가된 물리적 상호작용이 아니라 **고정 기저의 방정식 $i\hbar\partial_t|\psi\rangle = H_v|\psi\rangle$를 회전 좌표계로 변환할 때 곱의 미분법에서 생긴 수학적 항**이다.

- 고정 bare-valley 기저에서는 $\Delta_{\mathrm{int}}(X(t))$를 넣은 $H_v$로 진화시킨다.
- 순간 고유기저에서는 대각화한 $U^\dagger H_v U$에 기저 변환항을 더한다. 이 항을 빼면 바닥 상태에서 출발해도 모든 경로에서 $P_e=0$이라고 잘못 계산한다.
- 두 항을 같은 기저로 표현하는 것부터 확인해야 한다. 그림 9.4의 의도적 오류는 순간 기저의 변환항을 $U(\cdot)U^\dagger$로 고정 기저에 다시 옮긴 뒤 $H_v$에 더한 경우다. 이동하는 궤도 기저까지 포함할 때의 투영은 별도로 다룬다.

~~~{=latex}
\Needspace{86mm}
~~~

**예제 9.2 (같은 10 nm 경로를 $T = 10\,\mathrm{ns}, 1\,\mathrm{ns}, 0.1\,\mathrm{ns}$로 지날 때의 중앙 $\eta_v$ 계산).**
8장 예제 8.4의 $10\text{--}20\,\mathrm{nm}$ 구간에서 $\Delta_R$가 $+5$에서 $-5\,\mu\mathrm{eV}$로 선형 변하고 $\Delta_I = 5\,\mu\mathrm{eV}$라 하자. 총 통과 시간을 $T$라 하면 $\dot\Delta_{\mathrm{int}}=(-10\,\mu\mathrm{eV})/T$다. 아래 수식에서 $T_{\mathrm{ns}}=T/(1\,\mathrm{ns})$로 적는다.

- 정중앙($X = 15\,\mathrm{nm}$)에서 $\Delta_{\mathrm{int}} = 5i\,\mu\mathrm{eV}$이므로 $E_{\mathrm{VS}} = 10\,\mu\mathrm{eV}$다.
- 9.3절 공식을 적용하면 중앙 위상 회전율은 다음과 같다.
$$
\dot\phi_v = \frac{\operatorname{Im}\bigl[(-5i)(-10/T_{\mathrm{ns}})\bigr]}{5^2} = \frac{2}{T_{\mathrm{ns}}}\,\mathrm{rad/ns}.
$$
- $\hbar \simeq 0.6582\,\mu\mathrm{eV\cdot ns}$를 대입해 각 통과 시간의 $|V| = \hbar|\dot\phi_v|/2$와 $\eta_v = |V|/E_{\mathrm{VS}}$를 구하면 다음과 같다.

| 10 nm 통과 시간 $T$ | 셔틀링 속도 $v$ | 중앙 위상 회전율 $\lvert\dot\phi_v\rvert$ | 회전 결합 $\lvert V\rvert$ | 중앙 단열성 척도 $\eta_v$ |
|---:|---:|---:|---:|---:|
| $10\,\mathrm{ns}$ | $1\,\mathrm{m/s}$ | $0.20\,\mathrm{rad/ns}$ | $0.0658\,\mu\mathrm{eV}$ | $0.0066$ |
| $1\,\mathrm{ns}$ | $10\,\mathrm{m/s}$ | $2.00\,\mathrm{rad/ns}$ | $0.658\,\mu\mathrm{eV}$ | $0.0658$ |
| $0.1\,\mathrm{ns}$ | $100\,\mathrm{m/s}$ | $20.0\,\mathrm{rad/ns}$ | $6.58\,\mu\mathrm{eV}$ | $0.658$ |

![**그림 9.2.** 8장 예제 8.4의 10–20 nm 직선 경로($\Delta_{\mathrm{int}}: 5+5i \to 5i \to -5+5i\,\mu\mathrm{eV}$)를 통과 시간 $T = 0.1, 0.5, 1.0\,\mathrm{ns}$로 지날 때의 국소 물리량 프로파일. (a) 순간 간격 $E_{\mathrm{VS}}(X)$는 중앙 $X=15\,\mathrm{nm}$에서 최솟값 $10\,\mu\mathrm{eV}$를 찍는다. (b) 회전 결합 에너지 $|V(X)| = \hbar|\dot\phi_v|/2$는 중앙에서 최대가 되며 속도에 정비례한다. (c) 국소 단열성 척도 $\eta_v(X) = |V|/E_{\mathrm{VS}}$ 역시 중앙에서 정점을 찍는다($T=0.1\,\mathrm{ns}$일 때 $0.66$).](figures/rotating-frame-terms.png){#fig-rotating-frame-terms}

## 9.5 실제 슈뢰딩거 방정식 수치 적분과 좌표계 검증 {#sec-numerical-evolution}

국소 단열성 척도 $\eta_v(t)$는 위험 구간을 진단하는 유용한 지표이지만, **최종 밸리 여기 확률 $P_e$를 정확히 구하려면 출발부터 도착까지 전체 시간 진화를 적분해야 한다.** 경로 각 지점에서 생겨난 비단열 진폭들이 이동 중 쌓인 동역학 위상과 함께 서로 보강·상쇄 간섭을 일으키기 때문이다. [2]

예제 9.2의 $10\text{--}20\,\mathrm{nm}$ 직선 경로($\Delta_{\mathrm{int}}(s) = [(5 - 10s) + 5i]\,\mu\mathrm{eV}$, $s = t/T \in [0,1]$)에서 바닥 상태 $|g(0)\rangle$로 출발해 슈뢰딩거 방정식을 수치 적분한 결과가 그림 9.3과 아래 표다. 비교를 위해 매 순간 크기는 똑같되 위상만 $0^\circ$로 고정한 경로($\Delta_{\mathrm{fixed}}(s) = |\Delta_{\mathrm{int}}(s)|$)도 함께 적분했다.

![**그림 9.3.** 10–20 nm 경로의 고립된 2준위 모형의 수치 적분. (a) 통과 시간 $T$에 따른 최종 밸리 여기 확률 $P_e$. 위상이 고정된 경로(청록색 점선)는 모든 속도에서 정확히 $P_e = 0$인 반면, 위상이 $90^\circ$ 변하는 경로(갈색 실선)는 빠르게 지날수록 7장 문제 5의 급격한 변화의 극한($\sin^2 45^\circ = 0.5$)에 수렴하고 느리게 지날수록 간섭 잔물결을 남기며 0으로 떨어진다. (b) 이동 도중 순간 들뜬 상태 점유율 $|c_e(X)|^2$의 변화. $T = 0.25\,\mathrm{ns}$ 곡선에서 중간에 커졌다가 끝에서 약간 내려오는 간섭 효과가 보인다.](figures/excitation.png){#fig-excitation}

| 통과 시간 $T$ | 중앙의 $\eta_v$ | 위상 변하는 경로 $P_e$ | 위상 고정 경로 $P_e$ |
|---:|---:|---:|---:|
| $0.05\,\mathrm{ns}$ | $1.316$ | $0.476$ ($47.6\%$) | $0$ |
| $0.1\,\mathrm{ns}$ | $0.658$ | $0.411$ ($41.1\%$) | $0$ |
| $0.2\,\mathrm{ns}$ | $0.329$ | $0.221$ ($22.1\%$) | $0$ |
| $0.5\,\mathrm{ns}$ | $0.132$ | $0.000624$ | $0$ |
| $1.0\,\mathrm{ns}$ | $0.0658$ | $0.00126$ | $0$ |
| $2.0\,\mathrm{ns}$ | $0.0329$ | $0.000530$ | $0$ |
| $10.0\,\mathrm{ns}$ | $0.00658$ | $0.0000108$ | $0$ |

표에서 특히 흥미로운 지점을 눈여겨보자. $T = 0.5\,\mathrm{ns}$($P_e = 6.24\times 10^{-4}$)가 오히려 더 느린 $T = 1.0\,\mathrm{ns}$($P_e = 1.26\times 10^{-3}$)보다 최종 여기 확률이 작다! 이는 전체 통과 시간 $T$가 $0.5\,\mathrm{ns}$에 가까울 때 경로를 따라 쌓인 비단열 진폭들이 서로 상쇄 간섭을 일으키기 때문이며, **국소 $\eta_v$ 하나만으로 최종 확률 $P_e$를 단조롭게 읽어 낼 수 없는 이유**를 수치로 생생히 보여 준다. [2]

### 수치로 직접 확인하는 좌표계 동등성과 중복 계산 오류

9.4절에서 경고한 좌표계 변환과 중복 계산 오류를 같은 10–20 nm 경로에서 직접 코드로 검증한 결과가 그림 9.4다.

![**그림 9.4.** 네 가지 수치 구현의 비교. 고정 기저와 순간 기저에서 각각 올바른 식으로 적분한 두 곡선은 그림에서 겹친다. 순간 기저의 변환항을 생략하면 0이 나온다. 고정 기저에 변환항을 다시 옮겨 더하는 오류에서는 $T=0.1\,\mathrm{ns}$에서 $P_e\simeq0.801$이 나오며, 올바른 결과는 $0.411$이다.](figures/double-counting-trap.png){#fig-double-counting-trap}

## 9.6 밸리 준위 간격 지도에서 빠지는 정보 {#sec-lima-burkard}

### 사례 1 — 같은 $E_{\mathrm{VS}}(t)$, 전혀 다른 전이 확률 (Lima & Burkard, *PRB* 2025)

Lima와 Burkard(2025)는 유한한 셔틀링 구간에서 해밀토니안이 그리는 경로가 전이 확률을 좌우한다는 점을 분석했다. 여기서는 그 관점을 8장 그림 8.4에 적용해 따로 만든 세 경로를 비교한다. [3]

그림 9.5는 8장 그림 8.4의 궤적(최솟값 $E_{\mathrm{VS,min}} = 2\,\mu\mathrm{eV}$, 양 끝 $8.25\,\mu\mathrm{eV}$)으로 만든 교육용 계산이다.

- **경로 1 (고정 위상, $\Delta\phi = 0^\circ$):** 실수축 왕복 $\implies$ 모든 통과 시간에서 $P_e = 0$.
- **경로 2 (직선 원점 스침, $\Delta\phi \simeq 152^\circ$):** $\Delta = [(4-8s)+i]\,\mu\mathrm{eV}$ $\implies$ $T=0.5\,\mathrm{ns}$에서 $P_e = 0.787$, $T=1\,\mathrm{ns}$에서 $0.533$, $T=5\,\mathrm{ns}$에서 $0.048$.
- **경로 3 (두 배의 위상 변화).** 반지름은 경로 2와 같고, 위상은 $\phi_3(s)=2[\phi_2(s)-\phi_2(0)]$로 두었다. $T=5\,\mathrm{ns}$에서는 $P_e=0.069$로 경로 2의 $0.048$보다 크다. $T=0.5\,\mathrm{ns}$에서는 순서가 바뀌어 $0.237$과 $0.787$이 된다. 급격한 변화의 극한에서는 처음과 끝의 방향 차이가 중요하며, 문제 5에서 이를 계산한다.

![**그림 9.5.** 동일한 준위 간격을 갖는 세 경로의 교육용 수치 계산. (a) 복소평면 위의 세 경로(고정 위상 $0^\circ$, 직선 스침 $152^\circ$, 빠른 감기 $304^\circ$). (b) 세 경로의 순간 밸리 준위 간격 $E_{\mathrm{VS}}(s)$는 출발부터 도착까지 완벽히 겹친다. (c) 그러나 통과 시간 $T$에 따른 최종 밸리 여기 확률 $P_e(T)$는 세 경로에서 극적으로 달라진다.](figures/lima-burkard-demo.png){#fig-lima-burkard-demo}

### 사례 2 — 실험 지도의 해석 한계 (Volmer et al., *Nat. Commun.* 2026)

Volmer 등은 실제 Si/SiGe 소자에서 $E_{\mathrm{VS}}(X)$와 셔틀링 중 스핀 신호를 측정했다. 준위 간격 지도는 복소 결합의 크기를 알려 준다. 그림 9.5의 세 예처럼 크기만 주어지면 위상 경로가 여러 개 가능하므로 최종 밸리 여기 확률도 하나로 정해지지 않는다. 이 논문의 참고문헌 59에는 $g$-인자 지도를 활용해 복소 결합을 추정하는 별도 후속 연구가 실려 있다. [4]

### 셔틀링 속도에 따라 달라지는 전이

같은 공간 경로의 같은 위치에서는 속도를 높일 때 $|\dot\phi_v|$와 $\eta_v$가 함께 커진다. 최종 밸리 여기 확률은 그림 9.3처럼 간섭 때문에 속도에 대해 단조롭지 않을 수 있다. 다음 장에서는 **고립된 단일 회피 교차**에서, 바닥 밸리를 유지하려는 경우와 스핀–밸리 공명에서 원래 곱상태를 유지하려는 경우를 비교한다.

## 이해 확인 (개념 점검)

1. 밸리 결합 위상이 일정한 상태에서 $E_{\mathrm{VS}}$가 $100\,\mu\mathrm{eV}$에서 $5\,\mu\mathrm{eV}$로 줄었다. 왜 바닥 상태에 놓인 전자에 밸리 여기가 생기지 않는가?
2. 모든 시각 쌍에서 $[H_v(t_1),H_v(t_2)]=0$이면 무엇을 보장하는가? 공통 기저에서의 점유율과 에너지 기댓값을 따로 설명하라.
3. 고정 bare-valley 기저로 셔틀링 시뮬레이션 코드를 작성할 때, 순간 고유기저의 비단열 회전항 $-i\hbar U^\dagger\dot U$를 해밀토니안에 추가로 더해 주면 왜 안 되는가?
4. 회전 좌표계 유효 해밀토니안 $H_{\mathrm{inst}}$에서 "비대각 결합 / 대각 에너지 간격"의 비율이 왜 단열성 척도 $\eta_v$가 되는가?

**1번 해설.** 복소 밸리 간 결합의 위상 $\phi_v(X)$가 일정하게 유지되었기 때문이다. 위상이 고정되면 서로 다른 시각의 밸리 해밀토니안이 가환하여($[H_v(t_1), H_v(t_2)]=0$) 순간 고유기저가 회전하지 않는다. 고립된 2준위 밸리 블록에서는 크기 변화만으로 상태 전이가 생기지 않는다.

**2번 해설.** 모든 시각의 행렬이 쌍마다 가환하면 공통 고유기저를 잡을 수 있다. 그 기저에서 점유율은 일정하다. 이 예에서는 처음부터 바닥 상태에 있으므로 $\langle H_v\rangle=-\rho(t)$가 되어 크기가 달라질 때 에너지 기댓값도 변한다.

**3번 해설.** 고정 기저의 $H_v(X(t))$가 실제 진화를 정한다. $-i\hbar U^\dagger\dot U$는 같은 상태를 시간에 따라 바뀌는 기저로 적을 때 생기는 항이다. 두 식을 섞으면 같은 기저 변화의 효과가 다시 들어가 원래 문제와 다른 진화가 된다.

**4번 해설.** 한 순간의 행렬을 고정하면 비대각 원소가 만드는 작은 혼합 진폭은 1차 섭동론에서 $|V|/E_{\mathrm{VS}}$ 크기다. 이 비율은 그 위치의 회전 결합을 가늠하는 척도다. 도착 확률을 알려면 경로 전체에서 진폭과 상대위상을 함께 계산해야 한다.

## 계산 연습 문제

**문제 1 (선형 경로에서 위치별 $\dot\phi_v, |V|, \eta_v$ 계산).** 양자점이 통과 시간 $T = 4\,\mathrm{ns}$ 동안 이동할 때 복소 결합이 $\Delta_{\mathrm{int}}(t) = [(8 - 4t/(1\,\mathrm{ns})) + 4i]\,\mu\mathrm{eV}$ ($0 \le t \le 4\,\mathrm{ns}$)로 선형 변화한다.

**(a)** 출발 시각 $t = 0$과 중앙 시각 $t = 2\,\mathrm{ns}$에서 각각 $E_{\mathrm{VS}}$와 위상 회전율 $\dot\phi_v = \operatorname{Im}(\Delta^*\dot\Delta)/|\Delta|^2$를 구하라.

**(b)** 두 시각에서의 비대각 회전 결합 에너지 $|V| = \hbar|\dot\phi_v|/2$와 무차원 단열성 척도 $\eta_v$를 각각 계산하라 ($\hbar \simeq 0.6582\,\mu\mathrm{eV\cdot ns}$).

**문제 2 (주어진 국소 단열성 기준에 맞는 속도 구하기).** 어떤 저간격 포켓의 최소점 $X_\ast$에서 복소 결합이 $\Delta_{\mathrm{int}}(X_\ast) = 2i\,\mu\mathrm{eV}$이고, 공간 기울기가 $\partial_X\Delta_{\mathrm{int}}(X_\ast) = -0.8\,\mu\mathrm{eV/nm}$이다. 이 지점에서 국소 단열성 척도 $\eta_v \le 0.10$을 유지하려면 양자점의 셔틀링 속도 $v$ ($\mathrm{nm/ns} = \mathrm{m/s}$)는 최대 얼마 이하여야 하는가?

**문제 3 (순간 고유기저 행렬 $H_{\mathrm{inst}}$ 직접 구성하기).** 어떤 순간에 $E_{\mathrm{VS}} = 10\,\mu\mathrm{eV}$이고 $|\dot\phi_v| = 20\,\mathrm{rad/ns}$ ($\dot\phi_v > 0$)이다.

**(a)** 9.4절의 공식에 따라 $2\times 2$ 행렬 $H_{\mathrm{inst}}$(공통 대각 이동 포함 및 제외 두 형태 모두)를 숫자로 직접 적으라.

**(b)** 회전 좌표계 행렬 $H_{\mathrm{inst}}^{\mathrm{eff}}$의 유효 고유에너지 간격을 계산하고, 원래 $E_{\mathrm{VS}} = 10\,\mu\mathrm{eV}$와 비교하라.

**문제 4 (내적 $\langle e|\dot g\rangle$의 대칭성과 반에르미트 성질 검증).** 7.5절의 고유상태 $|g(t)\rangle, |e(t)\rangle$를 직접 미분해 아래 네 행렬원소를 모두 계산하라.
$$
\langle e|\dot e\rangle,\quad \langle g|\dot g\rangle,\quad \langle e|\dot g\rangle,\quad \langle g|\dot e\rangle .
$$
그리고 $-i\hbar U^\dagger\dot U$가 에르미트 행렬임을 확인하라.

**문제 5 (Lima & Burkard 비교 — 빠른 극한의 반전 이해하기).** 그림 9.5의 경로 2($\Delta\phi = 152^\circ$)와 경로 3($\Delta\phi = 304^\circ$)에서 통과 시간 $T \to 0$인 급격한 변화의 극한을 생각하자. 7장 문제 5의 공식 $P_e = \sin^2(\Delta\phi/2)$를 사용해 이 극한에서 두 경로의 $P_e$를 각각 계산하고, 왜 그림 9.5(c)의 왼쪽($T \ll 1\,\mathrm{ns}$)에서 위상이 더 많이 돌아간 경로 3이 오히려 경로 2보다 낮은 $P_e$로 수렴하는지 설명하라.

**문제 6 (고정 위상 경로의 동역학 위상 계산).** 결합이 $\Delta_{\mathrm{int}}(t) = [5 - 2t/(1\,\mathrm{ns})]\,\mu\mathrm{eV}$ ($0 \le t \le 2\,\mathrm{ns}$)로 양의 실수축 위에서만 변한다. 출발 시각 $t = 0$에서 바닥 상태 $|g\rangle = \frac{1}{\sqrt 2}(|+z\rangle - |-z\rangle)$에 준비했을 때, 시각 $t = 2\,\mathrm{ns}$에서의 정확한 상태 벡터 $|\psi(2\,\mathrm{ns})\rangle$와 공통 에너지 항을 뺀 해밀토니안에서 누적된 동역학 위상(라디안)을 구하라.

### 계산 연습 문제 풀이

**문제 1 풀이.** 시간 미분은 전 구간에서 일정하게 $\dot\Delta = -4\,\mu\mathrm{eV/ns}$다.

**(a)**

- $t = 0$: $\Delta = (8+4i)\,\mu\mathrm{eV}$, $|\Delta|^2 = 80\,(\mu\mathrm{eV})^2$, $E_{\mathrm{VS}} = 2|\Delta| \simeq 17.89\,\mu\mathrm{eV}$.
  $\Delta^*\dot\Delta = (-32+16i)\,(\mu\mathrm{eV})^2/\mathrm{ns}$, $\dot\phi_v = \frac{16}{80}\,\mathrm{rad/ns} = 0.20\,\mathrm{rad/ns}$.
- $t = 2\,\mathrm{ns}$: $\Delta = 4i\,\mu\mathrm{eV}$, $|\Delta|^2 = 16\,(\mu\mathrm{eV})^2$, $E_{\mathrm{VS}} = 2|\Delta| = 8.00\,\mu\mathrm{eV}$.
  $\Delta^*\dot\Delta = 16i\,(\mu\mathrm{eV})^2/\mathrm{ns}$, $\dot\phi_v = \frac{16}{16}\,\mathrm{rad/ns} = 1.00\,\mathrm{rad/ns}$.

**(b)** (a)에서 구한 각 위치의 위상 회전율을 $|V|=\hbar|\dot\phi_v|/2$에 넣는다. 그 위치의 준위 간격으로 나누면 $\eta_v$가 된다.

- $t = 0$: $|V| = 0.6582 \times 0.20 / 2 \simeq 0.0658\,\mu\mathrm{eV}$, $\eta_v = 0.0658 / 17.89 \simeq 0.0037$.
- $t = 2\,\mathrm{ns}$: $|V| = 0.6582 \times 1.00 / 2 \simeq 0.329\,\mu\mathrm{eV}$, $\eta_v = 0.329 / 8.00 \simeq 0.0411$.

중앙에서 간격이 줄어들고 위상 회전율이 5배 커지면서 $\eta_v$가 11배 이상 뛰었음을 볼 수 있다.

**문제 2 풀이.** 연쇄 법칙에서 $\dot\Delta = v\,\partial_X\Delta = -0.8\,v\,\mu\mathrm{eV/ns}$ ($v$는 $\mathrm{nm/ns} = \mathrm{m/s}$). $X_\ast$에서 $\Delta = 2i\,\mu\mathrm{eV}$이므로 $E_{\mathrm{VS}} = 4\,\mu\mathrm{eV}$이고:
$$
\dot\phi_v = \frac{\operatorname{Im}\bigl[(-2i)(-0.8\,v)\bigr]}{2^2} = \frac{1.6\,v}{4} = 0.4\,v\;(\mathrm{rad/ns}).
$$
문제에서 정한 국소 기준 $\eta_v = \frac{\hbar|\dot\phi_v|}{2 E_{\mathrm{VS}}} = \frac{0.6582 \times 0.4\,v}{2 \times 4} \le 0.10$을 풀면:
$$
v \le \frac{0.8}{0.6582 \times 0.4} \simeq 3.04\,\mathrm{nm/ns} = 3.04\,\mathrm{m/s}.
$$

**문제 3 풀이.**

**(a)** $\rho = E_{\mathrm{VS}}/2 = 5\,\mu\mathrm{eV}$, $\hbar\dot\phi_v/2 = 0.6582 \times 20 / 2 \simeq 6.58\,\mu\mathrm{eV}$다.
$$
H_{\mathrm{inst}} = \begin{pmatrix} 5 - 6.58 & +6.58 \\ +6.58 & -5 - 6.58 \end{pmatrix}
= \begin{pmatrix} -1.58 & +6.58 \\ +6.58 & -11.58 \end{pmatrix}\,\mu\mathrm{eV}.
$$
공통 대각 이동 $-6.58\,I$를 빼면:
$$
H_{\mathrm{inst}}^{\mathrm{eff}} = \begin{pmatrix} +5.00 & +6.58 \\ +6.58 & -5.00 \end{pmatrix}\,\mu\mathrm{eV}.
$$

**(b)** $H_{\mathrm{inst}}^{\mathrm{eff}}$의 고유값은 $\pm\sqrt{5.00^2 + 6.58^2} \simeq \pm 8.26\,\mu\mathrm{eV}$이므로 유효 간격은 $16.5\,\mu\mathrm{eV}$다. 비대각 회전 결합($6.58\,\mu\mathrm{eV}$)이 대각 에너지($5.00\,\mu\mathrm{eV}$)보다 커서 $\eta_v = 0.658$이며, 그 순간의 유효 행렬을 대각화할 때 혼합이 작지 않음을 보여 준다. $16.5\,\mu\mathrm{eV}$는 이 기저 변환을 포함한 진화 생성자의 고유값 차이다. 같은 순간에 소자의 밸리 분광으로 읽는 간격은 $10\,\mu\mathrm{eV}$다.

**문제 4 풀이.** $|\dot e\rangle = \frac{-i\dot\phi_v e^{-i\phi_v}}{\sqrt 2}|-z\rangle$, $|\dot g\rangle = \frac{+i\dot\phi_v e^{-i\phi_v}}{\sqrt 2}|-z\rangle$이므로 직접 내적하면:
$$
\langle e|\dot e\rangle = -\frac{i\dot\phi_v}{2},\qquad
\langle g|\dot g\rangle = -\frac{i\dot\phi_v}{2},\qquad
\langle e|\dot g\rangle = +\frac{i\dot\phi_v}{2},\qquad
\langle g|\dot e\rangle = +\frac{i\dot\phi_v}{2}.
$$
$\langle g|\dot e\rangle$에서 $\langle g|$의 $\langle -z|$ 성분과 $|\dot e\rangle$의 $|-z\rangle$ 성분 앞에 각각 마이너스가 붙는다. 두 위상 인자가 상쇄되면 곱은 $+i\dot\phi_v/2$다. 여기에 $-i\hbar$를 곱하면 다음 행렬을 얻는다.
$$
-i\hbar U^\dagger\dot U = -i\hbar\begin{pmatrix} -i\dot\phi_v/2 & +i\dot\phi_v/2 \\ +i\dot\phi_v/2 & -i\dot\phi_v/2 \end{pmatrix}
= \frac{\hbar\dot\phi_v}{2}\begin{pmatrix} -1 & +1 \\ +1 & -1 \end{pmatrix}.
$$
실수 대칭 행렬이므로 분명히 에르미트 행렬이다.

**문제 5 풀이.**

- 경로 2 ($\Delta\phi = 152^\circ$): $P_e = \sin^2(76^\circ) \simeq 0.941$ ($94.1\%$).
- 경로 3 ($\Delta\phi = 304^\circ$): $P_e = \sin^2(152^\circ) \simeq 0.220$ ($22.0\%$).

급격한 변화의 극한에서는 실제 상태 $|\psi\rangle$가 출발 방향에 가깝게 남는다. 이 상태를 도착점의 고유기저에 투영한다. 결과는 여기서 문제에 제시한 반올림 각도를 사용했다. 경로 2는 출발점과 거의 정반대($152^\circ$)로 끝나 대부분 들뜬 상태에 투영되지만, 경로 3은 $304^\circ$ 돌아 출발 방향과 $56^\circ$ 차이밖에 나지 않는 곳에 도착하므로 이 극한에서는 바닥 상태와 더 많이 겹친다.

**문제 6 풀이.** 위상이 $0^\circ$로 고정이므로 해밀토니안들이 가환하며 상태는 내내 $|g\rangle$에 머무르고 바닥 에너지 $E_g(t)=-[5-2t/(1\,\mathrm{ns})]\,\mu\mathrm{eV}$에 의한 동역학 위상만 쌓인다.
$$
\theta_{\mathrm{dyn}} = -\frac{1}{\hbar}\int_0^2 E_g(t)\,dt
= +\frac{1}{\hbar}\int_0^2 (5 - 2t)\,dt
= \frac{\bigl[5t - t^2\bigr]_0^2}{0.6582}
= \frac{6}{0.6582} \simeq 9.12\,\mathrm{rad}.
$$
여기서 적분 변수의 수치는 ns 단위다. 따라서 $|\psi(2\,\mathrm{ns})\rangle = e^{+i\cdot 9.12}\,|g\rangle$이며, 들뜬 상태 확률은 정확히 $P_e = 0$이다.

### 참고문헌

1. M. P. Losert et al., *PRX Quantum* **5**, 040322 (2024). §III–IV, 셔틀링 경로와 밸리 동역학. [DOI](https://doi.org/10.1103/PRXQuantum.5.040322)
2. D. M. Tong et al., *Physical Review Letters* **95**, 110407 (2005). 국소 단열 조건의 적용 한계. [DOI](https://doi.org/10.1103/PhysRevLett.95.110407)
3. J. R. F. Lima and G. Burkard, *Physical Review B* **111**, 235439 (2025). 유한 구간의 부분 Landau–Zener 모형과 셔틀링. [DOI](https://doi.org/10.1103/y4xf-zjjx)
4. M. Volmer et al., *Nature Communications* **17**, 5448 (2026). 컨베이어 소자의 $E_{\mathrm{VS}}$ 지도와 스핀 결맞음. [DOI](https://doi.org/10.1038/s41467-026-74382-5)
