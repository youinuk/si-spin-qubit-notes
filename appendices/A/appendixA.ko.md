---
title: "JAX 자동 미분과 설계 민감도"
lang: ko-KR
footer: "실리콘 양자점과 스핀 큐비트  /  부록 A"
---

# 부록 A. JAX 자동 미분과 설계 민감도

14장에서는 제만 간격이 $E_Z = 12\,\mu\mathrm{eV}$, 스핀–밸리 결합이 $M = 0.30\,\mu\mathrm{eV}$인 네 준위 모형을 시간 전진시켜 동시 반전 확률 $P_{\downarrow,e} \simeq 0.18726$을 얻었다. 이제 설계 단계의 질문으로 넘어가자. **결합 $M$을 $0.001\,\mu\mathrm{eV}$ 키우거나 미세자석(micromagnet) 두께 $h_z$를 $1\,\mathrm{nm}$ 바꿀 때 도착 확률이나 위상 오차가 얼마나 달라지는가?**

이 변화율($\partial L/\partial\theta$)이 바로 **설계 민감도(design sensitivity)**다. 이 부록에서는 순방향 시뮬레이션과 자동 미분(automatic differentiation, AD)의 적용 시점을 구분하고, 3변수 계산 그래프의 손계산으로 정방향(JVP)과 역방향(VJP)의 차이를 확인한 뒤, 14장의 중점 `expm` 전진기에 JAX 자동 미분을 적용해 중앙차분과 격자 수렴으로 교차 검증하는 절차까지 차례로 다룬다.

## A.1 순방향 계산, 물리 파이프라인, 그리고 사다리꼴 적분의 미분 {#sec-pipeline}

실제 셔틀링 소자 연구에서는 속도·자기장·경로 조합 수십 개(예: $72$개 제어 조건)에 대해 최종 오류 $E_i(\theta)$를 먼저 평가한다. **이 순방향 평가 단계에서는 자동 미분(`.grad()`)을 돌리지 않고, 각 조건에서 해밀토니안을 따라 시간 전진 적분기만 실행한다.** 자동 미분은 그다음 단계, 즉 순방향 계산 전체를 설계 매개변수 $\theta$에 대한 합성함수로 보고 민감도 기울기($\partial E_i/\partial\theta_j$)를 추출할 때 사용한다.

예를 들어 미세자석 두께 $h_z$ 같은 기하학 변수에서 출발해 최종 양자 손실까지 이어지는 파이프라인은 다음과 같은 합성함수 사슬을 이룬다(그림 A.1 상단).

$$
h_z \;\xrightarrow{\;f\;}\; a_n(\theta) \;\xrightarrow{\;g\;}\; \mathbf B(X(t)) \;\xrightarrow{\;h\;}\; H_4(X(t)) \;\xrightarrow{\;\texttt{expm}\;}\; |\psi_f\rangle \;\longrightarrow\; L(\theta).
$$

- **공간에서 시간으로:** 미세자석이 만드는 자기장 $\mathbf B(X)$는 공간의 함수이지만, 양자점이 경로 $X(t) = vt$를 따라 이동하므로 전자가 느끼는 해밀토니안은 시간의 함수 $H_4(X(t))$로 바뀐다.
- **푸리에 구적(`jnp.trapezoid`)의 자동 미분:** 자기장 계산에서 주기 $\ell$ 위의 공간 표본 $B(x_j;\theta)$를 사다리꼴 구적(가중치 $q_j$)으로 압축해 푸리에 계수 $a_n$을 뽑는 경우를 보자.
$$
a_n(\theta) \simeq \frac{2}{\ell}\sum_j q_j\,B(x_j;\theta)\cos\!\left(\frac{2\pi n x_j}{\ell}\right).
$$
  표본점 $x_j$와 가중치 $q_j$가 고정되어 있다면 $a_n$은 각 $B(x_j;\theta)$의 **선형 가중합**이다. 따라서 "적분의 미분은 미분의 적분"이라는 선형성에 따라, 역방향으로 들어온 기울기 $\bar a_n = \partial L/\partial a_n$에 가중치 $(2/\ell)q_j\cos(2\pi n x_j/\ell)$를 곱해 각 격자점 $\bar B_j = \partial L/\partial B(x_j)$로 분배하는 규칙(VJP)이 그대로 적용된다. 주기 $\ell$이나 격자가 $\theta$에 의존하면 표본점 $x_j$, 가중치 $q_j$, 앞의 계수 $2/\ell$, 코사인 함수의 변화도 함께 미분한다.
- **14장 모형과의 연결:** 아래 A.4절의 실습 코드가 $(E_Z, M)$에서 출발하는 이유는 14장의 네 준위 동역학과 직접 대조하기 위해서다. 여기서 얻는 $\partial P_{\downarrow,e}/\partial M$을 실제 소자의 $\partial P_{\downarrow,e}/\partial h_z$로 옮기려면 자기장 기울기와 계면 혼합이 $h_z$에 따라 어떻게 변하는지 정하는 앞단 모형이 추가로 필요하다.

![**그림 A.1.** 엔드투엔드 미분 가능한 셔틀링 시뮬레이터의 순방향 계산(위, 청록색)과 역모드 VJP 역전파(아래, 갈색 파선) 차원 흐름도. 예를 들어 $p$개 기하학 변수 $\to$ $3$개 푸리에 계수 $\to$ $1000$개 자기장 격자점 $\to$ $N$스텝 `expm` 적분 $\to$ 단일 스칼라 손실 $L$로 이어질 때, 역방향은 거대한 야코비안 행렬을 메모리에 통째로 만들지 않고 벡터–야코비안 곱(VJP) 클로저로 차원을 차례로 축약하며 모든 $p$개 기울기를 한 번의 역전파로 얻는다.](figures/autodiff-pipeline.png){#fig-autodiff-pipeline}

**예제 A.1 (사다리꼴 푸리에 투영의 VJP 분배 손계산).** 주기 $\ell$ 구간 $[0, \ell]$을 $4$등분해($x_j/\ell = 0, \frac{1}{4}, \frac{1}{2}, \frac{3}{4}, 1$) 사다리꼴 가중치 $q = (\frac{\ell}{8}, \frac{\ell}{4}, \frac{\ell}{4}, \frac{\ell}{4}, \frac{\ell}{8})$로 $1$차 코사인 계수 $a_1$을 계산하면 $\cos(2\pi x_j/\ell) = (+1, 0, -1, 0, +1)$이므로 다음과 같다.

$$
a_1 = \frac{2}{\ell}\left(\frac{\ell}{8}B_0 - \frac{\ell}{4}B_2 + \frac{\ell}{8}B_4\right)
= \frac{1}{4}B_0 - \frac{1}{2}B_2 + \frac{1}{4}B_4 .
$$

만약 뒷단 동역학에서 역전파되어 넘어온 기울기가 $\bar a_1 = \partial L/\partial a_1 = 4.0$이라면, `jnp.trapezoid`의 VJP는 각 위치의 자기장 민감도를 $\bar B_j = \bar a_1 (\partial a_1/\partial B_j) = (+1.0,\, 0,\, -2.0,\, 0,\, +1.0)$으로 즉시 분배한다. JAX가 `jnp.trapezoid`를 미분할 때 내부에서 수행하는 연산의 실체가 바로 이 가중 분배다.

\clearpage

## A.2 작은 계산 그래프의 손계산 — JVP와 VJP의 실체 {#sec-toy-graph}

"중간 단계를 다 계산해 메모리에 저장해야 하는데 왜 역모드 자동 미분이 수치 차분보다 빠른가?"라는 의문은 변수 $3$개짜리 작은 계산 그래프를 손으로 한 번 풀어 보면 명쾌하게 풀린다.

**예제 A.2 (3변수 계산 그래프의 순방향 패스, JVP, VJP 비교).** 입력 $\mathbf x = (x_1, x_2, x_3)$에서 중간 변수 $\mathbf y = (y_1, y_2)$를 거쳐 단일 스칼라 손실 $E$를 만드는 다음 함수를 $\mathbf x = (2, 3, 4)$에서 미분하자(그림 A.2(a)).

$$
y_1 = x_1 x_2,
\qquad
y_2 = x_1 + x_3,
\qquad
E = y_1^2 + y_2 .
$$

1. **순방향 패스 (1회 실행 및 중간값 저장):** $y_1 = 2\times 3 = 6$, $y_2 = 2 + 4 = 6$, $E = 6^2 + 6 = 42$. JAX는 `grad`나 `vjp`를 호출할 때 이 중간값 $(6, 6)$과 연산 족보를 메모리에 남긴다.
2. **역모드 패스 — VJP (단 1회 역전파로 3개 편미분 동시 산출):** 최종 출력의 시드 $\bar E = \partial E/\partial E = 1$에서 거꾸로 내려온다.
   - **단계 1 ($E \to \mathbf y$):** $\bar y_1 = \partial E/\partial y_1 = 2y_1 = 12$, $\bar y_2 = \partial E/\partial y_2 = 1 \implies \nabla_{\mathbf y} E = (12,\, 1)$.
   - **단계 2 ($\mathbf y \to \mathbf x$):** 국소 야코비안 행렬 $J_{\mathbf y,\mathbf x}$와 행벡터 $\nabla_{\mathbf y} E$를 한 번 곱한다(Vector–Jacobian Product).
$$
\begin{aligned}
\nabla_{\mathbf x} E &= (\nabla_{\mathbf y} E)\,J_{\mathbf y,\mathbf x}
= \begin{pmatrix} 12 & 1 \end{pmatrix}
\begin{pmatrix}
\partial y_1/\partial x_1 & \partial y_1/\partial x_2 & \partial y_1/\partial x_3\\
\partial y_2/\partial x_1 & \partial y_2/\partial x_2 & \partial y_2/\partial x_3
\end{pmatrix} \\
&= \begin{pmatrix} 12 & 1 \end{pmatrix}
\begin{pmatrix} 3 & 2 & 0 \\ 1 & 0 & 1 \end{pmatrix}
= \begin{pmatrix} 37 & 24 & 1 \end{pmatrix}.
\end{aligned}
$$
   특히 $x_1$은 $y_1$과 $y_2$ 두 갈래로 영향을 주므로, 역전파에서 두 경로의 기여가 자동으로 더해져 $\bar x_1 = 12\times 3 + 1\times 1 = 36 + 1 = 37$이 된다.
3. **정모드(forward mode) — JVP (방향별 1회, 3개 성분 모두 얻으려면 3회):** 방향 벡터 $\mathbf v = (1, 0, 0)^\mathsf T$를 넣으면 $\dot{\mathbf y} = J_{\mathbf y,\mathbf x}\mathbf v = (3, 1)^\mathsf T$, $\dot E = (12, 1)\cdot(3, 1) = 37$처럼 **한 번에 한 방향 미분($J\mathbf v$)만** 얻는다. 나머지 $\partial E/\partial x_2 = 24$, $\partial E/\partial x_3 = 1$을 얻으려면 $\mathbf v = (0,1,0)^\mathsf T, (0,0,1)^\mathsf T$로 JVP를 두 번 더 돌려야 한다.

> **핵심 포인트 — 거대한 야코비안 행렬을 메모리에 만들지 않는다:** 위 손계산에서는 원리를 보이려 $2\times 3$ 행렬 $J_{\mathbf y,\mathbf x}$를 명시적으로 적었지만, 실제 물리 시뮬레이터에서 변수가 수만 개일 때 JAX는 $1000\times 10000$ 같은 거대 야코비안을 메모리에 생성하지 않는다. 각 기본 연산(`*`, `+`, `cos`, `trapezoid`, `expm`)에 내장된 VJP 규칙 함수를 순서대로 호출해 **행벡터($\bar{\mathbf y}$)를 바로 다음 행벡터($\bar{\mathbf x}$)로 축약**한다. [2]

![**그림 A.2.** (a) 예제 A.2의 3변수 계산 그래프. 위쪽 검은 숫자는 순방향 중간값, 아래쪽 갈색 숫자는 역모드 VJP로 단 한 번에 계산된 기울기(adjoint)다. $x_1$에서는 두 경로의 기여($36+1=37$)가 합쳐진다. (b) 설계 변수 수 $p$에 따른 계산량 스케일링 도식. 단일 스칼라 손실의 역모드(`grad`)는 순방향 계산 비용 대비 일정한 배수로 그린 예다. 이 비율은 설명용이며 교차점도 실측값이 아니다. 한편, $72$개 출력 전체의 야코비안($72\times p$)은 입력이 작으면 `jacfwd`, 입력이 출력보다 크면 `jacrev`를 우선 후보로 둔다.](figures/toy-graph-vjp.png){#fig-toy-graph-vjp}

## A.3 시간 전진의 미분, 다출력 야코비안, 그리고 비용 {#sec-expm-and-cost}

### 1. 중점 규칙 `expm`과 비가환 프레셰 도함수

14장의 중점 규칙에서 매개변수를 $\theta = (E_Z, M)$라 두고 시간 구간 $[0, T]$를 $N$등분($\Delta t = T/N$)하자. 각 중점에서 해밀토니안 $H_j(\theta)$를 만들고 행렬 지수로 상태를 전진시킨다.

$$
U_j(\theta) = \exp\!\left[-\frac{i}{\hbar}H_j(\theta)\,\Delta t\right],
\qquad
|\psi_{j+1}\rangle = U_j(\theta)\,|\psi_j\rangle .
$$

매개변수 $\theta$를 조금 바꾸면 그 단계의 전진 연산자 $U_j$와 직전까지 누적된 상태 $|\psi_j\rangle$가 함께 변하므로, 곱의 미분법에 의해 두 효과가 더해진다.

$$
\partial_\theta |\psi_{j+1}\rangle
= (\partial_\theta U_j)\,|\psi_j\rangle + U_j\,\partial_\theta |\psi_j\rangle .
$$

여기서 **행렬 지수의 미분에는 곱의 순서가 결정적**이다. $A = -i H_j \Delta t/\hbar$, $D = \partial_\theta A$라 하면, $A$와 $D$가 교환하면($[A,D]=0$) 도함수는 $e^A D$로 단순화된다. 일반적으로 $[H_j, \partial_\theta H_j] \neq 0$이므로 정확한 미분은 **프레셰 도함수(Fréchet derivative)**로 주어진다(연습 문제 5에서 구체적 $2\times 2$ 행렬로 차이를 확인한다). [1]

$$
\partial_\theta e^A = \mathcal L(A, D) = \int_0^1 e^{(1-s)A}\,D\,e^{sA}\,ds .
$$

실습 코드에서는 `jax.scipy.linalg.expm`에 내장된 행렬 지수 JVP/VJP 규칙이 이 프레셰 도함수를 자동으로 처리한다. [1]

### 2. JVP, VJP, 그리고 다출력 야코비안 ($m \times p$)

제어 조건 $m$개(예: $m = 72$개 속도·자기장·경로 조합)에서 얻은 실수 관측량 벡터를 $\mathbf E(\theta) \in \mathbb R^m$, 설계 변수 수를 $p$라 하면 야코비안 $J_{ij} = \partial E_i/\partial\theta_j$의 크기는 $m \times p$다.

| 묻는 질문 | 수학적 계산 | JAX 호출 |
|----------------------------------------|--------------------|----------------------------|
| 설계를 방향 $\mathbf v \in \mathbb R^p$로 움직일 때 조건별 변화는? | $J\mathbf v$ | `jax.jvp` |
| 조건별 결과에 가중치 $w \in \mathbb R^m$를 줄 때 설계 기울기는? | $w^\mathsf T J$ | `jax.vjp` |
| 단일 스칼라 손실 $L(\theta)$의 모든 $p$개 변수 기울기는? | $\nabla_\theta L$ | `jax.grad` |
| 모든 조건과 모든 설계변수의 민감도 지도는? | $J \in \mathbb R^{m\times p}$ | `jax.jacfwd` 또는 `jax.jacrev` |

예를 들어 가중 손실 $L = \sum_i w_i E_i$는 출력 공간의 가중치 $w$를 한 번 역전파해 $\nabla_\theta L = J^\mathsf T w$를 얻는다. 한 조건의 미분으로 나머지 조건을 대신할 수 없고, 평균 손실에서는 조건 간 증감이 상쇄될 수 있으므로 민감도 지도는 야코비안의 각 행을 따로 살펴본다. 한편 `jax.vmap`은 조건별 평가를 병렬 배치로 묶는 변환이며 그 자체로 미분을 수행하지 않는다. [2]

### 3. 역모드 비용의 정확한 읽기 — 스칼라 손실 vs 다출력 야코비안

**예제 A.3 (설계 변수 $p = 1000$개일 때의 비용 비교와 적용 경계).** 단일 순방향 시뮬레이션이 $1$초 걸린다고 가정하자.

- **단일 스칼라 손실 $L(\theta) \in \mathbb R$ ($m = 1, p = 1000$):** 중앙차분은 변수마다 양쪽($\theta_k \pm h$)을 평가하므로 총 $2p = 2000$회(약 $2000$초, 전진차분도 $1001$초)가 필요하다. 반면 역모드 자동 미분(`jax.grad`)은 순방향 패스 $1$회와 역방향 패스 $1$회(기본 연산으로 구성된 계산에서 순방향 연산량 대비 상수 배라는 원리)만으로 $1000$개 편미분을 모두 산출한다.
- **다출력 야코비안 $\mathbf E(\theta) \in \mathbb R^{72}$ ($m = 72$개 조건 전체):** $72\times p$ 행렬 전체를 구하는 작업은 스칼라 손실과 다르다. 정방향(`jacfwd`)은 입력 차원 $p$에, 역방향(`jacrev`)은 출력 차원 $m = 72$에 비례한다(그림 A.2(b)). 따라서 설계 변수가 $p = 10$개처럼 $72$보다 훨씬 작으면 오히려 `jacfwd`를 우선 후보로 두고, $p = 200$개처럼 $72$보다 크면 `jacrev`를 우선 후보로 둔다.
- **메모리–시간 트레이드오프 (Space–Time Trade-off):** 역모드는 중간 상태를 기억해야 하므로 메모리 사용량이 늘어난다. 실제 실행 시간은 `expm` 역전파 비용, 시간 스텝 수 $N$, 배치 크기, 최초 JIT 컴파일 시간에 좌우되며, 긴 시간 전진에서는 중간 상태를 일부만 저장하고 역전파 중 다시 계산하는 **체크포인팅(`jax.checkpoint`)**으로 메모리와 계산량을 맞바꾼다. [2]


**물리 검산 · 주기 자기장을 지날 때 누적 위상.** 스핀 축이 일정하고 밸리와의 결합을 끈 극한에서 $B_z(X)=B_0+a\cos(kX)$, $k=2\pi/\ell$로 두자. $X=vt$로 거리 $d=vT$를 이동하면, $\phi=(g\mu_B/\hbar)\int_0^T B_z(vt)\,dt$이고 푸리에 진폭 $a$에 대한 민감도는
$$
\frac{\partial\phi}{\partial a}=\frac{g\mu_BT}{\hbar}\frac{\sin(kd)}{kd}.
$$
한 주기($d=\ell$)의 양·음 기여는 상쇄된다. 4분의 1주기($d=\ell/4$)에서는 비율이 $2/\pi$다. 같은 자기장 진폭을 바꿔도 경로 길이에 따라 누적 위상의 응답이 달라진다. 이 해석해는 자기장 구적과 위상 미분을 점검할 기준으로 쓸 수 있다.

\clearpage

## A.4 14장 네 준위 모형으로 JAX 수치 확인 {#sec-ch14-check}

이제 14장의 네 준위 교육용 경로($|\uparrow, g\rangle$ 입력, $X: -5 \to +5\,\mathrm{nm}$, $T = 1.2\,\mathrm{ns}$, $\kappa = 0.10\,\mu\mathrm{eV}$, 기준점 $\theta = (E_Z, M) = (12.0, 0.30)\,\mu\mathrm{eV}$)에 JAX 자동 미분을 직접 적용한다. `autodiff_shuttle.py`에서는 64비트 연산(`jax_enable_x64=True`)을 켠 뒤 각 중점에 `jax.scipy.linalg.expm`을 적용하고 `jax.lax.scan`으로 $N$단계를 순서대로 전진시킨다. 도착 곱기저의 세 번째 성분이 $|\downarrow, e\rangle$이므로 그 진폭의 절댓값 제곱을 실수 스칼라로 반환한다.

**예제 A.4 (중점 개수 $N$에 따른 확률과 민감도 수렴 및 야코비안 검산).**

| 중점 개수 $N$ | $P_{\downarrow,e}$ | $\partial P_{\downarrow,e}/\partial E_Z$ ($(\mu\mathrm{eV})^{-1}$) | $\partial P_{\downarrow,e}/\partial M$ ($(\mu\mathrm{eV})^{-1}$) |
|---:|---:|---:|---:|
| $40$ | $0.187257763$ | $-0.12331951$ | $1.11350348$ |
| $80$ | $0.187260789$ | $-0.12331931$ | $1.11351480$ |
| $160$ | $0.187261430$ | $-0.12331927$ | $1.11351695$ |
| $320$ | $0.187261583$ | $-0.12331926$ | $1.11351744$ |
| $640$ | $0.187261621$ | $-0.12331926$ | $1.11351756$ |

- **국소 1차 예측과 비선형 한계:** $N = 160$에서 $M$을 $0.001\,\mu\mathrm{eV}$ 올리면 1차 예측은 $\Delta P_{\downarrow,e} \simeq 1.113517 \times 0.001 \simeq +0.001114$ ($+0.1114$퍼센트포인트)이며 실제 재계산 결과($+0.001115$)와 거의 완벽히 일치한다. 반면 $\Delta M = +0.05\,\mu\mathrm{eV}$처럼 크게 바꾸면 실제 값($0.24509$)과 1차 접선($0.24294$) 사이에 비선형 곡률 차이($+0.00215$)가 벌어진다(그림 A.3(a)).
- **두 이동 시간의 야코비안:** 같은 $10\,\mathrm{nm}$ 경로에서 같은 상태로 출발한다. 두 이동 시간은 $T_{(1)}=1.2\,\mathrm{ns}$, $T_{(2)}=2.4\,\mathrm{ns}$다. 각각 $P_i=P_{\downarrow,e}(T_{(i)})$를 구한다. $N=160$에서 $(P_1,P_2)=(0.18726143,0.09289176)$다. 아래 행렬에서 행은 이동 시간에, 열은 $(E_Z,M)$에 대응한다. 두 열의 단위는 모두 $(\mu\mathrm{eV})^{-1}$이다.

$$
J = \frac{\partial(P_1,\,P_2)}{\partial(E_Z,\,M)}
\simeq \begin{pmatrix}
-0.12331927 & 1.11351695\\
-0.50853753 & 0.17075100
\end{pmatrix}.
$$

  $M$만 바꾸는 방향 $\mathbf v=(0,1)^\mathsf T$의 JVP는 둘째 열이다. 같은 단위의 에너지 변화를 비교하면 빠른 이동에서는 $M$에, 느린 이동에서는 $E_Z$에 더 민감하다. 가중치 $w=(0.25,0.75)$의 VJP는 두 행을 섞은 $w^\mathsf T J$ 한 줄을 반환한다.

아래 다섯 줄로 기본값 $N=160$에서의 기준 확률, 기울기, 야코비안을 확인할 수 있다.

~~~python
import jax
from autodiff_shuttle import jnp, flip_probability, two_duration_probabilities

theta = jnp.array([12.0, 0.30])
value, gradient = jax.value_and_grad(flip_probability)(theta)
J = jax.jacrev(two_duration_probabilities)(theta)
~~~

![**그림 A.3.** (a) $N = 160$에서 $M$에 따른 비선형 곡선 $P_{\downarrow,e}(M)$과 $M = 0.30\,\mu\mathrm{eV}$에서의 AD 1차 접선(기울기 $1.114\,(\mu\mathrm{eV})^{-1}$). 작은 변화에서는 정밀하게 일치하고 큰 변화에서는 곡률 차이가 나타난다. (b) $N = 40\text{--}640$에서 기준($N = 2560$) 대비 확률 $P_{\downarrow,e}$와 도함수 $\partial_M P_{\downarrow,e}$가 모두 $O(\Delta t^2)$로 함께 수렴한다.](figures/sensitivity-landscape.png){#fig-sensitivity-landscape}

## A.5 이중 검증(중앙차분·격자 수렴), 64비트, 잡음, 그리고 위상 손실 {#sec-validation}

자동 미분은 선택한 이산 계산에 연쇄법칙을 적용해 도함수를 평가한다. 수치 정밀도는 사용한 연산과 자료형의 영향을 받는다. 따라서 검증에서는 두 질문을 반드시 분리해 확인해야 한다.

1. **같은 이산 계산을 정확히 미분했는가? (중앙차분 검증):** $N = 160$을 고정하고 $M$만 $M \pm h$로 바꾼 중앙차분 $D_h P = [P(M+h) - P(M-h)]/(2h)$를 AD 값과 비교한다. 그림 A.4(a)는 SciPy 구현의 차분을 같은 격자의 64비트 프레셰 도함수와 비교한다. 전체를 64비트로 계산하면 $h=10^{-4}\,\mu\mathrm{eV}$에서 차이가 약 $2.6\times10^{-8}\,(\mu\mathrm{eV})^{-1}$다. 행렬 지수와 상태 전진에 SciPy의 복소 단정밀도 자료형을 쓰면 작은 $h$에서 반올림 오차가 더 빨리 커진다. 행렬 구성에는 두 경우 모두 64비트 연산이 일부 들어가며, 적절한 자료형과 $h$는 검증 허용오차에 맞춰 고른다.
2. **시간 격자를 더 잘게 쪼개도 민감도가 유지되는가? (격자 수렴 및 SciPy 교차 대조):** 중앙차분과의 일치만으로는 이산화 오차를 알 수 없다. 그림 A.3(b)처럼 $N$을 $40$에서 $640$까지 늘려 확률과 도함수가 함께 $O(\Delta t^2)$로 수렴하는지 확인하고, `autodiff_shuttle.py` 안의 독립 SciPy 중점 전진기와 $N = 160$에서의 JAX 순방향 확률이 $10^{-13}$ 이내로 일치하는지도 교차 대조한다.

![**그림 A.4.** (a) $N = 160$에서 중앙차분 간격 $h$에 따른 $|D_h P - \partial_M P|$ 오차. 64비트(청록색)는 $O(h^2)$ 절단 오차(갈색 파선)를 따라 $10^{-10}$대까지 내려가지만, SciPy 복소 단정밀도 전진(회색)은 반올림 오차 벽에 일찍 가로막힌다. (b) 위상 손실의 도함수 비교. 주기적 손실 $L_\phi = 1 - \cos\delta\phi$의 도함수 $\sin\delta\phi$(청록색)는 $\pm\pi$에서 매끄럽지만, 제곱 손실 $\tfrac12\operatorname{wrap}(\delta\phi)^2$의 도함수 $\operatorname{wrap}(\delta\phi)$(갈색 파선)는 $\pm\pi$ 분지 절단(branch cut)에서 $2\pi$만큼 불연속 도약한다.](figures/central-difference.png){#fig-central-difference}

\clearpage

### 전하 잡음(공통 난수)과 주기적 위상 손실

**예제 A.5 (공통 난수 재사용과 위상 경계 $179^\circ$ vs $-179^\circ$).**

- **전하 잡음과 공통 난수(Common Random Numbers, CRN):** 확률적 위치 잡음 $\delta X_r = \sigma_X z_r$가 있을 때, 기준점과 $M \pm h$에서 매번 새 난수를 뽑으면 표본 흔들림이 $1/(2h)$로 증폭되어 차분 검증이 망가진다. 모든 평가에서 **동일한 표준 정규 표본 $z_r$**을 재사용해 표본 평균을 미분하고, 표본 수에 대한 수렴은 별도로 확인한다(`autodiff_shuttle.py`의 CRN 검증 참조). 스핀 결맞음은 13–14장처럼 밀도행렬을 먼저 평균한 뒤 절댓값을 취한다.
- **위상을 손실로 쓸 때:** 래핑된 위상(wrapped phase)을 $\alpha=\operatorname{wrap}(\delta\phi)\in[-\pi,\pi)$라 하자. 제곱 손실 $L_{\mathrm{wrap}}=\alpha^2/2$의 도함수는 분지 절단 밖에서 $\alpha$이고, $\delta\phi=\pi$를 지날 때 $+\pi$에서 $-\pi$로 뛴다(그림 A.4(b)). 주기적 손실 $1-\cos\delta\phi$의 도함수는 $\sin\delta\phi$로 경계에서도 매끄럽다. 한편 목표 위상이 $179^\circ$, 결과가 $-179^\circ$일 때는 두 위상이 원 위에서 $2^\circ$ 차이 난다. 따라서 $1-\cos 2^\circ\simeq6.09\times10^{-4}$다. 복소 신호 $z$가 0에 가까우면 위상 자체가 불안정하므로 필요에 따라 $|z-z_{\mathrm{tar}}|^2$처럼 복소 진폭 전체를 비교한다.

## 이해 확인 (개념 점검) {#sec-concept-check}

1. 72개 제어 조건의 최종 오류 $E_i(\theta)$ 자체를 구할 때와 그 민감도 $\partial E_i/\partial\theta_j$를 구할 때, JAX의 `expm` 순방향 적분과 자동 미분은 각각 언제 사용하는가?
2. `jax.vmap`은 자동 미분 연산인가? 다출력 야코비안($72 \times p$)을 구할 때 `vmap`과 `jacfwd`/`jacrev`의 역할을 구분하라.
3. 시간 격자 $N = 160$에서 자동 미분과 중앙차분이 $10^{-10}$까지 일치했다면, 그 민감도 값이 연속 시간 슈뢰딩거 방정식의 정확한 도함수임을 보장하는가?
4. 그림 A.4(a)에서 $h$를 계속 줄일 때 중앙차분이 오히려 나빠질 수 있는 이유를 설명하라.

## 계산 연습 문제 {#sec-exercises}

**문제 1 (국소 1차 민감도 예측과 실제 비선형 오차).** A.4절 표($N = 160$)에서 $E_Z = 12\,\mu\mathrm{eV}$를 고정하고 $M$을 $0.30$에서 $0.29\,\mu\mathrm{eV}$로 줄일 때, (a) 1차 민감도로 예측한 $\Delta P_{\downarrow,e}$와 새 확률을 구하라. (b) $M = 0.29\,\mu\mathrm{eV}$의 실제 중점 계산값이 $P_{\downarrow,e} = 0.176228$이라면 1차 근사 오차는 얼마인가?

**문제 2 (가중 손실의 VJP와 개별 민감도 정보).** A.4절의 $2\times 2$ 야코비안을 사용해 $L = 0.25 P_1 + 0.75 P_2$의 $\partial L/\partial E_Z$와 $\partial L/\partial M$을 각각 계산하라. 이 가중 기울기 벡터 하나로 두 이동 시간 각각의 민감도를 복원할 수 있는가?

**문제 3 (변형 3변수 계산 그래프의 VJP 손계산).** $y_1 = x_1^2 + x_2$, $y_2 = x_2 x_3$, $E = y_1 y_2$로 정의된 계산 그래프를 $\mathbf x = (1, 2, 3)$에서 평가한다.
(a) 순방향 패스로 $y_1, y_2, E$를 구하라.
(b) 역방향 패스(VJP)로 $\nabla_{\mathbf y} E$와 국소 야코비안 $J_{\mathbf y,\mathbf x}$를 적은 뒤, 단 한 번의 행렬 곱으로 $\nabla_{\mathbf x} E = (\partial E/\partial x_1, \partial E/\partial x_2, \partial E/\partial x_3)$를 구하고 $x_2$에서 두 경로가 어떻게 합산되는지 보이라.

**문제 4 (다출력 야코비안에서 `jacfwd` vs `jacrev` 선택).** (a) $72$개 제어 조건과 $p = 10$개 자석 변수($72\times 10$), (b) $72$개 조건과 $p = 200$개 변수($72\times 200$), (c) 단일 스칼라 손실과 $p = 1000$개 변수($1\times 1000$)에 대해 각각 정방향(`jacfwd`)과 역방향(`jacrev`/`grad`) 중 어느 쪽을 우선 후보로 잡아야 하는지 이유와 함께 설명하라.

**문제 5 (비가환 $2\times 2$ 행렬 지수의 프레셰 도함수 vs 단순 곱 $e^A D$).** $A = -i\frac{\pi}{2}\sigma_z = \operatorname{diag}(-i\pi/2,\, +i\pi/2)$, $D = -i\sigma_x = \begin{pmatrix}0 & -i\\ -i & 0\end{pmatrix}$라 하자.
(a) 단순 공식 $e^A D$의 $(0,1)$ 원소를 구하라.
(b) 정확한 프레셰 도함수 $\mathcal L(A, D) = \int_0^1 e^{(1-s)A} D e^{sA}\,ds$의 $(0,1)$ 원소를 직접 적분해 구하고, 왜 두 결과가 크기와 위상 모두 다른지 설명하라.

**문제 6 (중앙차분 일치와 격자 의존성 진단).** $N = 160$에서 자동 미분과 중앙차분이 잘 일치했는데, $N = 320$으로 늘리자 두 방법이 함께 다른 값으로 움직였다. 원인은 무엇이며 다음에 무엇을 확인해야 하는가?

\Needspace{30mm}

### 이해 확인 해설

**1번 해설.** $72$개 조건의 최종 오류 $E_i(\theta)$ 자체를 구할 때는 순방향 시간 전진(`expm` 적분)만 수행한다. 자동 미분은 그 순방향 함수를 $\theta$의 함수로 미분해 설계 민감도($\partial E_i/\partial\theta_j$)를 추출할 때 발동된다.

**2번 해설.** 아니다. `jax.vmap`은 여러 조건이나 표본을 배치로 한꺼번에 평가하는 벡터화 변환이지 미분 변환이 아니다. 미분은 `jacfwd`(입력 방향별 JVP)나 `jacrev`(출력 방향별 VJP)가 담당하며, `vmap`은 그 안의 다조건 평가를 병렬화하는 데 함께 조합한다.

**3번 해설.** 보장하지 않는다. 중앙차분과의 일치는 **고정된 $N = 160$ 이산 계산**을 버그 없이 미분했다는 뜻일 뿐, 시간 간격 $\Delta t = T/N$에 따른 이산화 오차가 충분히 작다는 증거는 아니다. 반드시 $N$을 늘려 확률과 도함수의 격자 수렴을 따로 검증해야 한다.

**4번 해설.** 두 확률의 차가 작아지면 반올림 오차를 작은 $2h$로 나누게 된다. 자료형의 정밀도가 낮을수록 이 현상이 더 큰 $h$에서 나타날 수 있다. $h$를 여러 값으로 바꾸어 결과가 안정적인 구간을 찾는다.

\Needspace{42mm}

### 계산 연습 문제 풀이

**문제 1 풀이.**

(a) $N = 160$ 표의 $\partial P_{\downarrow,e}/\partial M = 1.11351695\,(\mu\mathrm{eV})^{-1}$을 쓰면 $\Delta P_{\downarrow,e} \simeq 1.11351695 \times (-0.01) = -0.011135$다. 따라서 1차 예측 확률은 $0.187261 - 0.011135 = 0.176126$이다(약 $1.11$퍼센트포인트 감소).

(b) 실제 중점 계산값($0.176228$)과의 차이는 $0.176228 - 0.176126 = +0.000102$ ($0.01$퍼센트포인트 수준)로, $\Delta M = -0.01\,\mu\mathrm{eV}$에서는 1차 근사가 매우 잘 맞음을 알 수 있다.

**문제 2 풀이.**

$J$의 첫째 행에 $0.25$, 둘째 행에 $0.75$를 곱해 더한다. 두 행은 각각 두 이동 시간에 대응한다.
$$
\begin{aligned}
\frac{\partial L}{\partial E_Z} &= 0.25(-0.12331927) + 0.75(-0.50853753) \simeq -0.41223296\,(\mu\mathrm{eV})^{-1},\\
\frac{\partial L}{\partial M} &= 0.25(1.11351695) + 0.75(0.17075100) \simeq +0.40644249\,(\mu\mathrm{eV})^{-1}.
\end{aligned}
$$
가중합은 두 출력에서 스칼라 하나를 만드는 다대일 연산이므로, 합산된 기울기만으로 두 이동 시간 조건의 개별 민감도를 역산할 수는 없다. 개별 값을 보려면 각 관측량의 도함수 또는 전체 야코비안을 구해야 한다.

**문제 3 풀이.**

(a) 순방향 패스: $y_1 = 1^2 + 2 = 3$, $y_2 = 2\times 3 = 6$, $E = 3\times 6 = 18$.

(b) $\nabla_{\mathbf y} E = (\partial E/\partial y_1,\, \partial E/\partial y_2) = (y_2, y_1) = (6, 3)$이고, 국소 야코비안은 $J_{\mathbf y,\mathbf x} = \begin{pmatrix} 2x_1 & 1 & 0 \\ 0 & x_3 & x_2 \end{pmatrix} = \begin{pmatrix} 2 & 1 & 0 \\ 0 & 3 & 2 \end{pmatrix}$다. VJP를 한 번 곱하면:
$$
\nabla_{\mathbf x} E = \begin{pmatrix} 6 & 3 \end{pmatrix}\begin{pmatrix} 2 & 1 & 0 \\ 0 & 3 & 2 \end{pmatrix}
= \begin{pmatrix} 12 & 6(1)+3(3) & 6 \end{pmatrix}
= \begin{pmatrix} 12 & 15 & 6 \end{pmatrix}.
$$
$x_2$는 $y_1$ 경로($6\times 1 = 6$)와 $y_2$ 경로($3\times 3 = 9$)를 통해 모두 $E$에 영향을 주므로 역전파에서 두 기여가 더해져 $15$가 된다.

\Needspace{38mm}

**문제 4 풀이.**

정방향(`jacfwd`)은 입력 수 $p$번의 JVP를, 역방향(`jacrev`)은 출력 수 $m$번의 VJP를 수행한다.

- (a) $72\times 10$ ($p = 10 \ll m = 72$): **`jacfwd`** 우선 후보.
- (b) $72\times 200$ ($m = 72 < p = 200$): **`jacrev`** 우선 후보.
- (c) $1\times 1000$ ($m = 1 \ll p = 1000$): **`jax.grad`**(역모드 $1$회)가 압도적으로 유리하다. (실제 선택은 메모리와 컴파일 후 실행 시간 실측으로 최종 확정한다.)

**문제 5 풀이.**

(a) $e^A = \operatorname{diag}(e^{-i\pi/2},\, e^{+i\pi/2}) = \operatorname{diag}(-i,\, +i)$이므로 $(e^A D)_{01} = (-i)(-i) = -1$이다.

(b) $e^{(1-s)A} D e^{sA}$의 $(0,1)$ 원소는 $e^{-i\frac{\pi}{2}(1-s)}(-i)e^{+i\frac{\pi}{2}s} = (-i)(-i)e^{i\pi s} = -e^{i\pi s}$다. 이를 $0$에서 $1$까지 적분하면:
$$
\mathcal L(A, D)_{01} = -\int_0^1 e^{i\pi s}\,ds
= -\left[\frac{e^{i\pi s}}{i\pi}\right]_0^1
= -\frac{-1 - 1}{i\pi}
= \frac{2}{i\pi} = -\frac{2i}{\pi} \simeq -0.6366i .
$$
$[A, D] = -i\frac{\pi}{2}[\sigma_z, -i\sigma_x] = -i\pi\sigma_y \neq 0$이어서 $A$와 $D$가 교환하지 않으므로 단순 곱 $e^A D$($=-1$)는 크기($1$ vs $2/\pi$)와 위상(실수 vs 순허수)이 모두 틀린다.

**문제 6 풀이.**

각 시간 격자($N = 160$과 $N = 320$)에서 해당 이산 계산 자체는 올바르게 미분했지만, $N = 160$의 시간 간격 $\Delta t$가 아직 충분히 작지 않아 이산화 오차가 남아 있다는 뜻이다. 같은 $\theta$에서 $N$을 $640, 1280$으로 더 늘려 확률과 도함수가 모두 $O(\Delta t^2)$로 목표 허용오차 아래까지 수렴하는지 확인하고, 별도로 다른 적분기(`DOP853`)와 순방향 값도 대조해야 한다.

## 재현 파일과 참고문헌 {#sec-references}

편집 원본의 `autodiff_shuttle.py`는 CPU JAX(64비트 설정)와 SciPy로 본문의 모든 표, 3변수 손계산, 야코비안·JVP·VJP, SciPy 교차 대조, 중앙차분 스윕, 공통 난수(CRN) 검증을 한 번에 재현한다. `draw_figures.py`는 그림 A.1–A.4를 생성한다. 최초 JIT 호출에는 컴파일 시간이 포함되므로 실행 시간 비교는 준비 실행(warm-up) 뒤에 따로 잰다.

1. JAX 공식 문서. [행렬 지수 `jax.scipy.linalg.expm`](https://docs.jax.dev/en/latest/_autosummary/jax.scipy.linalg.expm.html) · [64비트 설정(`jax_enable_x64`)](https://docs.jax.dev/en/latest/default_dtypes.html).
2. JAX 공식 문서. [JVP와 VJP (The Autodiff Cookbook)](https://docs.jax.dev/en/latest/jacobian-vector-products.html) · [자동 미분 소개](https://docs.jax.dev/en/latest/automatic-differentiation.html).
