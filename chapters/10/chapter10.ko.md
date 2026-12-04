---
title: "회피 교차와 Landau–Zener 동역학"
lang: ko-KR
footer: "실리콘 양자점과 스핀 큐비트  /  10장"
---

# 10장. 회피 교차와 Landau–Zener 동역학

셔틀링 중 바닥 밸리 상태를 유지하려면 작은 밸리 간격 구간을 느리게 지나가는 편이 유리한 경우가 있다. 스핀–밸리 공명에서는 원래 스핀을 유지하려고 빠르게 지나갈 수 있다. 두 경우를 비교하려면 **고정 기저에서 상태가 같은지**와 **순간 고유에너지의 위아래 순위가 같은지**를 먼저 구분해야 한다.

## 10.1 단순 교차 vs 회피 교차 — 결합이 없으면 무조건 전이될까? {#sec-crossing-vs-anticrossing}

두 고정 상태 $A,B$의 에너지가 같아지는 순간을 생각하자. 두 상태 사이의 비대각 결합이 통과 내내 0이면, 해밀토니안은 이 기저에서 줄곧 대각이다. 따라서 $A$로 출발한 상태는 위상만 얻으며 $A$에 남는다.

- **디아바틱(diabatic) 상태 $A,B$.** 이 모형에서 두 고정 기저 상태를 이렇게 부른다. 비대각 결합을 껐을 때 그림의 직선이 각 상태의 에너지다.
- **순간 고유에너지 가지.** 비대각 결합을 포함한 해밀토니안을 매 순간 대각화하면 위아래의 두 곡선이 나온다. 결합이 있으면 두 곡선은 최소 간격 $2|\Delta_\perp|$을 두고 벌어진다.

![**그림 10.1.** (a) 단순 교차. 왼쪽 아래에 있던 $A$는 오른쪽 위에서도 $A$다. (b) 회피 교차. 표준 단일 통과의 멀리 떨어진 양 끝에서 읽으면, 아래 가지로 출발한 상태는 확률 $P_{\mathrm{nonad}}$로 위 가지에 도착해 $A$를 유지하고, 확률 $1-P_{\mathrm{nonad}}$로 아래 가지에 도착해 $B$가 된다.](figures/crossing.png){#fig-crossing}

천천히 통과할 때 왼쪽 아래와 오른쪽 아래는 같은 **에너지 가지**지만, 교차에서 충분히 멀리 떨어진 두 끝에서는 각각 $A$와 $B$에 해당한다. 빠르게 통과할 때는 같은 **기저 상태** $A$에 남는 경향이 크다. 이때 통과 전후의 에너지 순위가 바뀌므로, 아래 가지에서 출발해 위 가지에 도착한다.

## 10.2 표준 Landau–Zener 공식과 두 확률의 정확한 뜻 {#sec-lz-formula}

고정 기저 순서를 $(A,B)$로 두고, 두 디아바틱 상태의 에너지 차이 $E_A-E_B$를 디튜닝 $\varepsilon(t)$라 하고, 교차 시각 $t_\ast$ 부근에서 시간에 따라 직선으로 쓸고 지나가는 **스윕(sweep)**을 $\varepsilon(t) = \alpha(t - t_\ast)$로 두자. 여기서 $|\alpha|$는 한 준위의 기울기가 아니라 **두 직선 상태의 에너지 차이가 단위 시간당 변하는 변화율인 스윕률(sweep rate, 단위: $\mu\mathrm{eV/ns}$)**다. 표준 2준위 Landau–Zener 해밀토니안은 다음과 같다. [1]

$$
\begin{aligned}
H_{\mathrm{LZ}}(t) &= \frac{\alpha(t-t_\ast)}{2}\,\tau_z
 + \operatorname{Re}\Delta_\perp\,\tau_x-\operatorname{Im}\Delta_\perp\,\tau_y\\
&= \begin{pmatrix}
+\alpha(t-t_\ast)/2 & \Delta_\perp\\
\Delta_\perp^* & -\alpha(t-t_\ast)/2
\end{pmatrix}.
\end{aligned}
$$

각 시각의 두 순간 고유에너지 차이는 $E_+(t) - E_-(t) = 2\sqrt{(\varepsilon(t)/2)^2 + |\Delta_\perp|^2}$이므로 교차점($\varepsilon = 0$)에서의 최소 에너지 간격은 $2|\Delta_\perp|$다.

결합 $\Delta_\perp$가 일정하고 디튜닝 스윕이 $t \to -\infty$에서 $t \to +\infty$까지 무한 시간 동안 완벽한 직선으로 진행되는 이상적 단일 통과(single passage)에서, 아래쪽 가지로 출발한 전자가 **단열 곡선(아래쪽 $\cap$ 가지)을 따라가지 못하고 위쪽 $\cup$ 가지로 뛰어넘을 확률(비단열 통과 확률)**은 다음 닫힌 식으로 주어진다. [1]

$$
\boxed{P_{\mathrm{nonad}} = \exp\!\left[-\frac{2\pi|\Delta_\perp|^2}{\hbar|\alpha|}\right].}
$$

| 도착점에서 묻는 질문 (아래 가지 출발) | 확률 |
|---|---|
| 아래쪽 $\cap$ 곡선을 **이탈**해 위쪽 $\cup$ 곡선으로 갔는가? ($=$ 출발한 디아바틱 상태 유지) | $P_{\mathrm{nonad}}$ |
| 아래쪽 $\cap$ 곡선을 **따라가** 도착점에서도 아래쪽 가지에 남았는가? ($=$ 다른 디아바틱 상태로 변환) | $1 - P_{\mathrm{nonad}}$ |

그림 10.1처럼 $\alpha>0$이면 출발점의 아래 가지가 $A$다. $\Delta_\perp=0$이면 식은 $P_{\mathrm{nonad}}=1$을 준다. 이 값은 통과 뒤 $A$가 위쪽 에너지에 놓일 확률 $100\%$를 뜻하며, $A\to B$ 전환 확률은 $0\%$다. 따라서 어느 확률이 오류인지는 마지막에 어떤 상태를 유지하려는가에 달려 있다.

**속도를 바꾸면.** 같은 공간 경로에서 결합 크기와 디튜닝의 공간 기울기를 고정하면 $|\alpha|$는 통과 속도에 비례한다. 표준 단일 통과에서 속도가 커질수록 $P_{\mathrm{nonad}}$는 커지고 $1-P_{\mathrm{nonad}}$는 작아진다.

## 10.3 복소 결합 궤적의 국소 선형화와 단위 해독 {#sec-complex-linearization}

이제 8–9장에서 다룬 복소 밸리 간 결합 $\Delta_{\mathrm{int}}(t)$의 궤적을 표준 LZ 공식에 어떻게 연결하는지 살펴보자. 복소평면에서 $\Delta_{\mathrm{int}}(t)$가 원점 $(0, 0)$에 가장 가까이 접근하는 시각을 $t_\ast$라 하자.

- **아래첨자 별표($\ast$) vs 위첨자 별표($*$):** 아래첨자 $\ast$는 켤레복소수가 아니라 **"원점에 가장 가까워지는 최소 간격의 순간 $t_\ast$에서 평가한 값"**을 가리키는 라벨이다($\Delta_\ast = \Delta_{\mathrm{int}}(t_\ast)$, $\dot\Delta_\ast = \dot\Delta_{\mathrm{int}}(t_\ast)$). 켤레복소수는 위첨자 $\Delta^*$로 구분한다.

최소 간격 시각 $t_\ast$ 주변에서 곡선 $\Delta_{\mathrm{int}}(t)$를 1차 테일러 전개(접선 직선 근사)하면 다음과 같다.

$$
\Delta_{\mathrm{int}}(t) \simeq \Delta_\ast + \dot\Delta_\ast\,(t - t_\ast).
$$

접선이 0이 아닌 매끄러운 내부의 양의 간격 최솟값에서는 원점 거리 제곱의 시간 미분이 0이다: $\frac{d}{dt}|\Delta_{\mathrm{int}}|^2\big|_{t_\ast} = 2\operatorname{Re}(\Delta_\ast^* \dot\Delta_\ast) = 0$. 이는 기하학적으로 **원점에서 $\Delta_\ast$로 향하는 반지름 벡터와 그 지점의 접선 속도 벡터 $\dot\Delta_\ast$가 정확히 $90^\circ$ 수직**임을 뜻한다(그림 10.2(a)). 따라서 블로흐 구에서 접선 방향을 새 $z'$축으로, 반지름 방향을 새 $x'$축으로 잡는 고정 기저 회전을 하면 $H_v(t)$의 선형 근사가 표준 LZ 형태로 변환되며, 두 핵심 매개변수는 다음처럼 대응된다. 접선 변화율이 0이면 이 선형 스윕 모형을 적용할 수 없다. [2]

$$
\boxed{|\Delta_\perp| = |\Delta_\ast| = \frac{E_{\mathrm{VS,min}}}{2},
\qquad
|\alpha| = 2|\dot\Delta_\ast| = 2 |v_\ast| \left|\partial_X \Delta_{\mathrm{int}}(X_\ast)\right|.}
$$

![**그림 10.2.** 복소평면 궤적의 국소 선형화와 표준 LZ 매개변수 추출. (a) 일반적인 매끄러운 최소점에서는 원점→$\Delta_\ast$ 반지름(수직 최단 거리 $|\Delta_\perp| = |\Delta_\ast|$)과 접선 변화율 $\dot\Delta_\ast$가 직교한다. (b) 9장의 10–20 nm 직선 예시($T = 2\,\mathrm{ns}$). 복소평면의 축은 거리(nm)가 아니라 결합 에너지($\mu\mathrm{eV}$)이며, $\dot\Delta_\ast = -5\,\mu\mathrm{eV/ns}$에서 스윕률는 두 배인 $|\alpha| = 10\,\mu\mathrm{eV/ns}$가 된다.](figures/tangent.png){#fig-tangent}

### 스윕률에 왜 2배가 붙는가

실공간의 이동 속도를 복소 결합의 변화율로 바꾸고, 두 디아바틱 에너지의 차이를 구하면 된다.

1. **복소평면의 축은 거리(nm)가 아니라 에너지($\mu\mathrm{eV}$)다:** 실공간 셔틀링 속도 $v$($\mathrm{nm/ns}$)에 소자의 공간 기울기 $\partial_X\Delta_{\mathrm{int}}$($\mu\mathrm{eV/nm}$)를 곱한 $\dot\Delta_\ast = v\cdot\partial_X\Delta_{\mathrm{int}}$는 이미 **시간당 에너지 변화율($\mu\mathrm{eV/ns}$)** 단위를 갖는다. $\dot\Delta_\ast$와 $\alpha$는 둘 다 똑같은 $\mu\mathrm{eV/ns}$ 단위다.
2. **왜 2배가 붙는가?** 9장의 $10\text{--}20\,\mathrm{nm}$ 경로를 $T = 2\,\mathrm{ns}$로 지나는 예를 보자(그림 10.2(b)). 실공간 속도는 $v = 10/2 = 5\,\mathrm{nm/ns}$, 공간 기울기는 $-1\,\mu\mathrm{eV/nm}$이므로 $\dot\Delta_\ast = -5\,\mu\mathrm{eV/ns}$다. $u=(t-t_\ast)/(1\,\mathrm{ns})$로 놓으면 $\Delta_{\mathrm{int}}=(-5u+5i)\,\mu\mathrm{eV}$이고, 밸리 해밀토니안은 다음과 같다.
$$
H_v(t) = \operatorname{Re}\Delta\,\tau_x - \operatorname{Im}\Delta\,\tau_y = (-5u\,\tau_x - 5\,\tau_y)\,\mu\mathrm{eV}.
$$
서로 직교하는 두 방향을 새 축으로 잡아 $\sigma'_z = \tau_x$, $\sigma'_x = -\tau_y$로 이름을 바꾸면 정확히 표준 LZ 행렬이 된다.
$$
H_v(t) = (-5u\,\sigma'_z + 5\,\sigma'_x)\,\mu\mathrm{eV}
= \begin{pmatrix} -5u & 5 \\ 5 & +5u \end{pmatrix}\,\mu\mathrm{eV}.
$$
첫째 대각 원소의 기울기는 $-5\,\mu\mathrm{eV/ns}$, 둘째는 $+5\,\mu\mathrm{eV/ns}$다. 디튜닝 $\varepsilon$은 첫째 대각 에너지에서 둘째를 뺀 값이다. 두 기울기의 차를 구하면 스윕률은 $\alpha=\dot\varepsilon=-10\,\mu\mathrm{eV/ns}$다. 두 기저 상태의 순서를 바꾸면 부호가 바뀌고 $|\alpha|$는 그대로다.

## 10.4 두 가지 다른 '위험 지점' — 왜 속도의 효과가 정반대인가? {#sec-two-danger-zones}

순수 밸리 여기와 스핀–밸리 공명에서는 마지막에 보존하려는 상태가 다르다. 먼저 네 곱상태의 에너지를 써서 공명하는 두 상태를 찾아보자.

**예제 10.1 (4준위 스핀–밸리 계에서 $|\uparrow,g\rangle$와 $|\downarrow,e\rangle$의 교차 숫자 계산).**
자기장이 일정해 제만 간격 $E_Z = 50\,\mu\mathrm{eV}$(스핀 $\uparrow = +25$, $\downarrow = -25\,\mu\mathrm{eV}$)이고, 양자점이 왼쪽에서 오른쪽으로 이동하며 밸리 준위 간격이 $E_{\mathrm{VS}} = 80 \to 50 \to 20\,\mu\mathrm{eV}$로 줄어든다고 하자. 스핀–밸리 결합이 없을 때 네 곱상태의 에너지(스핀 에너지 $+$ 밸리 에너지)는 다음과 같다.

| 4준위 곱상태 | $E_{\mathrm{VS}} = 80\,\mu\mathrm{eV}$ (왼쪽) | $E_{\mathrm{VS}} = 50\,\mu\mathrm{eV}$ (공명) | $E_{\mathrm{VS}} = 20\,\mu\mathrm{eV}$ (오른쪽) |
|---|---:|---:|---:|
| $\lvert \uparrow, e\rangle$ | $+25 + 40 = +65\,\mu\mathrm{eV}$ | $+25 + 25 = +50\,\mu\mathrm{eV}$ | $+25 + 10 = +35\,\mu\mathrm{eV}$ |
| **$\lvert \uparrow, g\rangle$** | **$+25 - 40 = -15\,\mu\mathrm{eV}$** | **$+25 - 25 = 0\,\mu\mathrm{eV}$** | **$+25 - 10 = +15\,\mu\mathrm{eV}$** |
| **$\lvert \downarrow, e\rangle$** | **$-25 + 40 = +15\,\mu\mathrm{eV}$** | **$-25 + 25 = 0\,\mu\mathrm{eV}$** | **$-25 + 10 = -15\,\mu\mathrm{eV}$** |
| $\lvert \downarrow, g\rangle$ | $-25 - 40 = -65\,\mu\mathrm{eV}$ | $-25 - 25 = -50\,\mu\mathrm{eV}$ | $-25 - 10 = -35\,\mu\mathrm{eV}$ |

맨 위($|\uparrow,e\rangle$)와 맨 아래($|\downarrow,g\rangle$)는 멀리 떨어져 절대 만나지 않는다. 오직 가운데 두 상태인 $|\uparrow,g\rangle$와 $|\downarrow,e\rangle$만 $E_Z = E_{\mathrm{VS}} = 50\,\mu\mathrm{eV}$에서 에너지가 0으로 교차한다. 오른쪽에서 $|\uparrow,g\rangle$의 에너지가 $+15\,\mu\mathrm{eV}$로 올라간 이유는 스핀이 뒤집혀서가 아니라, **밸리 여기 비용($E_{\mathrm{VS}}$)이 싸지면서 스핀을 위로 세워 두는 비용($E_Z$)이 상대적으로 더 비싸졌기 때문**이다.

여기에 두 상태를 연결하는 스핀–밸리 결합 행렬원소 $M = \langle\uparrow,g|H_{\mathrm{sv}}|\downarrow,e\rangle$이 0이 아니면 공명 부근에서 결합이 일정하다고 보는 두 준위 모형에 최소 간격 $2|M|$의 회피 교차가 열린다(그림 10.3(b)). (이 $M$이 미시적으로 어디서 오며 언제 0이 되는지는 11–12장에서 깊이 다룬다.)

### 왜 두 위험 지점의 안전 경로와 속도 의존성이 정반대인가?

순수 밸리 문제에서 지키려는 상태는 이동에 따라 방향이 변하는 순간 바닥 상태다. 스핀–밸리 공명에서는 양쪽에서 밸리 바닥 상태와 원래 스핀의 곱상태를 유지하는 것이 목표다. 아래 비교는 각 교차를 따로 다루고, 양 끝에서 상태를 구별하기 쉬운 표준 LZ 근사다.

| 비교 항목 | 위험 지점 1: 낮은 $E_{\mathrm{VS}}$ 밸리 여기 | 위험 지점 2: 스핀–밸리 공명 ($E_Z \approx E_{\mathrm{VS}}$) |
|---|---|---|
| X자 직선 (디아바틱 상태) | 고정된 bare-valley 중첩 상태 | 공명 부근에서 디아바틱 상태로 근사한 곱상태 A $= \lvert \uparrow,g\rangle$, B $= \lvert \downarrow,e\rangle$ |
| $\cup / \cap$ 곡선 (단열 가지, adiabatic branch) | **아래 곡선 $= \lvert g\rangle$, 위 곡선 $= \lvert e\rangle$** | 왼쪽 $\lvert \uparrow,g\rangle$가 오른쪽 $\lvert \downarrow,e\rangle$로 바뀌는 곡선 |
| 지키고 싶은 안전한 결과 | 아래 곡선($\lvert g\rangle$) 유지 $\implies$ **단열 통과 ($1-P_{\mathrm{nonad}}$)** | 원래 스핀 $\lvert \uparrow,g\rangle$ 유지 $\implies$ **직선 통과 ($P_{\mathrm{nonad}}$)** |
| 피하려는 결과 | 위 곡선($\lvert e\rangle$) 점프 $\implies$ **$P_{\mathrm{nonad}}$** | 아래 곡선 타고 스핀 반전($\lvert \downarrow,e\rangle$) $\implies$ **$1-P_{\mathrm{nonad}}$** |
| 최소 간격 및 스윕률 | $E_{\mathrm{VS,min}} = 2\lvert \Delta_\ast\rvert$, $\lvert \alpha_v\rvert = 2\lvert \dot\Delta_\ast\rvert$ | $2\lvert M\rvert$, $\lvert \alpha_{\mathrm{sv}}\rvert = \left\lvert \frac{d(E_Z - E_{\mathrm{VS}})}{dt}\right\rvert$ |
| **셔틀링 속도 $v$를 높이면?** | $P_{\mathrm{nonad}}$ 증가 $\implies$ **밸리 여기 오류 증가** | $1-P_{\mathrm{nonad}}$ 감소 $\implies$ **스핀 뒤집힘 오류 감소** |

\setkeys{Gin}{height=77mm}

![**그림 10.3.** 고립된 두 교차의 비교. (a) 순수 밸리 모형에서는 아래 가지에 남을 확률이 $1-P_{\mathrm{nonad}}$다. (b) 스핀–밸리 공명에서는 원래 곱상태에 남을 확률이 $P_{\mathrm{nonad}}$다. (b)의 공명 갭은 보기 쉽게 확대했다. (c) 예제 10.2에서 두 오류 확률의 합을 비용으로 놓았다. 이 비용은 약 $3.66\,\mathrm{m/s}$에서 최소다.](figures/two-danger-zones.png){#fig-two-danger-zones}

\setkeys{Gin}{height=58mm}


**예제 10.2 (셔틀링 속도 창 수치 계산 — 그림 10.3(c) 검산).**
속도의 수치를 $u_v=v/(1\,\mathrm{m/s})$라 하자. 어떤 셔틀링 경로가 (i) $|\Delta_\perp| = 2.0\,\mu\mathrm{eV}$($E_{\mathrm{VS,min}} = 4.0\,\mu\mathrm{eV}$, $|\partial_X\Delta| = 1.0\,\mu\mathrm{eV/nm} \implies |\alpha_v| = 2u_v\,\mu\mathrm{eV/ns}$)인 저간격 포켓과 (ii) $|M| = 0.15\,\mu\mathrm{eV}$($2|M| = 0.30\,\mu\mathrm{eV}$, $|\partial_X(E_Z-E_{\mathrm{VS}})| = 2.0\,\mu\mathrm{eV/nm} \implies |\alpha_{\mathrm{sv}}| = 2u_v\,\mu\mathrm{eV/ns}$)인 스핀–밸리 공명 지점을 모두 지난다고 하자(고립 단일 통과 근사).

- **느린 이동 ($v = 0.5\,\mathrm{m/s}$, $|\alpha| = 1.0\,\mu\mathrm{eV/ns}$):**
  - 밸리 여기 오류: $P_{\mathrm{val}} = \exp\!\left(-\frac{2\pi(2.0)^2}{0.6582 \times 1.0}\right) \simeq 2.6\times 10^{-17}$ (사실상 0).
  - 스핀–밸리 반전 오류: $P_{\mathrm{sv}} = 1 - \exp\!\left(-\frac{2\pi(0.15)^2}{0.6582 \times 1.0}\right) \simeq 0.193$ (19.3% 반전).
- **중간 속도 ($v = 4.0\,\mathrm{m/s}$, $|\alpha| = 8.0\,\mu\mathrm{eV/ns}$):**
  - 밸리 여기 오류: $P_{\mathrm{val}} \simeq 0.0085$ ($0.85\%$).
  - 스핀–밸리 반전 오류: $P_{\mathrm{sv}} \simeq 0.0265$ ($2.65\%$). 총합 약 $3.5\%$로 크게 줄어든다(최솟값 $v \approx 3.66\,\mathrm{m/s}$에서 약 $3.4\%$).
- **빠른 이동 ($v = 20\,\mathrm{m/s}$, $|\alpha| = 40\,\mu\mathrm{eV/ns}$):**
  - 스핀–밸리 반전 오류는 $0.54\%$로 아주 작아지지만, 밸리 여기 확률은 $38.5\%$다.

이 예제의 비용은 두 국소 오류 확률의 합이다. 속도를 $u_v$로 나타내면 $C(u_v)=e^{-A/u_v}+1-e^{-B/u_v}$이고, 위 수치를 넣으면 $A\simeq19.09$, $B\simeq0.1074$다. 속도를 높이면 밸리 여기 오류는 커지고 스핀–밸리 반전 오류는 작아진다. 비용을 미분하면 두 오류의 변화율이 더해진다.

$$
\frac{dC}{du_v}=\frac{Ae^{-A/u_v}-Be^{-B/u_v}}{u_v^2}.
$$

두 미분항의 크기가 같아지는 조건은 $Ae^{-A/u_v}=Be^{-B/u_v}$다. 이를 풀면 $u_v=(A-B)/\ln(A/B)\simeq3.66$이다. 이 값보다 작은 속도에서는 $dC/du_v<0$, 큰 속도에서는 $dC/du_v>0$이므로 비용이 최소가 된다. 이때 밸리 여기 오류는 약 $0.55\%$, 스핀–밸리 반전 오류는 약 $2.89\%$이며, 반올림 전 값으로 더한 비용은 약 $3.43\%$다.

경로 전체의 실패 확률을 구하려면 앞선 전이가 다음 통과에 미치는 영향과 위상까지 계산해야 한다. 저간격 구간의 속도를 위치에 따라 조절하는 연구는 10.5절에서 소개한다. [2]

## 10.5 Landau–Zener 공식을 과하게 일반화하면 안 되는 네 가지 이유 {#sec-lz-limits}

표준 LZ 공식은 직관과 척도 어림에 탁월하지만, 실제 Si/SiGe 양자점 셔틀링의 전체 동역학을 단일 LZ 공식 하나로 대체해서는 안 된다. 대표적인 네 가지 한계를 수치와 문헌으로 확인하자.

### 한계 1 — 유한한 시작·끝점 경계 효과 (무한 시간 가정 위반)

10.3절의 $T = 2\,\mathrm{ns}$ 직선 예시($|\Delta_\perp| = 5\,\mu\mathrm{eV}$, $|\alpha| = 10\,\mu\mathrm{eV/ns}$)를 표준 LZ 공식에 넣으면 다음과 같다.

$$
P_{\mathrm{nonad}}^{\mathrm{LZ}}
= \exp\!\left[-\frac{2\pi \times 5^2}{0.6582 \times 10}\right]
\simeq e^{-23.865} \simeq 4.32 \times 10^{-11}.
$$

그런데 9장 9.5절 표에서 똑같은 직선의 **유한 구간 $10\text{--}20\,\mathrm{nm}$** ($\Delta_{\mathrm{int}}: +5+5i \to -5+5i\,\mu\mathrm{eV}$)에서 고정 기저 슈뢰딩거 방정식을 수치 적분하면 **$P_e \simeq 5.30 \times 10^{-4}$**가 나온다. 표준식 결과와 약 $1.23\times10^7$배 차이가 난다.

출발점과 도착점의 $|\varepsilon|$는 $10\,\mu\mathrm{eV}$로 최소 간격과 같다. 따라서 양 끝에서도 순간 고유상태의 방향이 시간에 따라 바뀐다. 이 예처럼 유한 구간을 일정한 속도로 시작하고 끝내면, 시작점과 끝점 부근에서 생긴 여기 진폭이 최종값에 기여한다. 두 진폭에는 서로 다른 위상이 붙어 느린 통과에서도 진동과 상쇄가 나타날 수 있다. [4]

그림 10.4에서는 경계 위치만 바꾸고 결합과 스윕률을 같은 값으로 비교했다. 넓은 구간은 양 끝의 $|\varepsilon|/(2|\Delta_\perp|)=10$, 좁은 구간은 2다. 예를 들어 $|\alpha|=10\,\mu\mathrm{eV/ns}$에서 표준값은 $0.02196$, 넓은 구간은 $0.02200$, 좁은 구간은 $0.03037$이다. 경계를 멀리 두면 이 예에서 표준값에 가까워진다.

![**그림 10.4.** 표준 무한 시간 LZ 공식과 유한 구간 수치 적분의 비교. 두 수치 계산은 각 구간의 순간 바닥 상태에서 시작해 끝의 순간 들뜬 상태에 투영했다. 결합은 $|\Delta_\perp|=2\,\mu\mathrm{eV}$로 같고, 양 끝은 좁은 구간에서 $\operatorname{Re}\Delta=\pm4\,\mu\mathrm{eV}$, 넓은 구간에서 $\pm20\,\mu\mathrm{eV}$다.](figures/lz-vs-finite.png){#fig-lz-vs-finite}

### 한계 2 — 연속된 여러 저간격 포켓과 위상 간섭 (Landau–Zener–Stückelberg 간섭)

긴 셔틀링 경로에는 낮은 $E_{\mathrm{VS}}$ 구간이 여러 번 나타날 수 있다. 첫 번째 통과에서 바닥과 들뜬 상태의 진폭이 갈라지면, 두 번째 통과까지 두 성분이 서로 다른 위상을 얻는다. 두 번째 통과에서 같은 최종 상태에 도달하는 두 진폭을 더할 때 보강 또는 상쇄 간섭이 생긴다. 상대위상에는 교차 사이의 동역학 위상과 각 교차의 스토크스(Stokes) 위상이 포함된다. [1]

그림 10.5는 $\Delta_{\mathrm{int}}(s)=[15(4(s-0.5)^2-0.36)+1.5i]\,\mu\mathrm{eV}$인 교육용 경로를 적분한 결과다. 여기서 $s=t/T$다. 두 교차의 단일 LZ 확률을 같은 $P_1$로 두고 경로 간 위상을 평균하면, 한 번만 가지가 바뀔 확률은 $2P_1(1-P_1)$다. 전체 경로에서 위상 관계를 유지해 적분한 결과은 $T=2.0\,\mathrm{ns}$에서 $0.985$, $T=2.5\,\mathrm{ns}$에서 $0.026$이다.

![**그림 10.5.** 연속된 두 저간격 포켓 통과 시 나타나는 LZS 위상 간섭. (a) $s=0.2$와 $s=0.8$에서 최소 간격 $3.0\,\mu\mathrm{eV}$를 지나는 이중 포켓 경로. (b) 총 통과 시간 $T$에 따른 최종 여기 확률. 비간섭 이중 LZ 근사 $2P_1(1-P_1)$는 청록색 파선이다. 위상 관계를 유지한 수치 적분(갈색 실선)에서 여기 확률의 골과 봉우리는 포켓 사이에 쌓인 위상에 따라 거의 $0$에서 거의 $1$까지 달라진다.](figures/double-crossing-lzs.png){#fig-double-crossing-lzs}

### 한계 3·4 — 비선형 궤적과 다른 준위의 참여

전이에 기여하는 구간에서 복소 궤적의 곡률이나 속도 변화가 크면, 그 구간을 접선 하나로 근사하기 어렵다. 밸리 여기와 스핀–밸리 공명이 겹치면 네 스핀–밸리 상태를 함께 계산해야 할 수 있다. 높은 궤도까지 실질적으로 점유된다면 해당 궤도 준위도 기저에 포함한다.

### 실제 문헌 및 실험 사례

- **사례 1 — 국소 LZ 동역학을 이용한 셔틀링 속도 프로파일 제어 (Oda, Losert & Kestner, *PRL* 2026):** 작은 $E_{\mathrm{VS}}$ 영역의 비단열 동역학을 국소 LZ 모형과 연결하고, 위험 지점 주변의 국소적인 셔틀링 속도 프로파일을 능동적으로 조절해 밸리 여기와 그 뒤를 잇는 스핀 탈위상(spin dephasing)을 크게 억제하는 프로토콜을 제안했다. [2]
- **사례 2 · 컨베이어 소자의 스핀 결맞음 (Volmer 등, *Nat. Commun.*, 2026).** 연구진은 위치별 밸리 준위 간격과 셔틀링 후 스핀 신호를 측정했다. 자기장을 바꿔 이동하는 스핀의 공명 지점과 매우 작은 밸리 간격 구간을 비교하고, 서로 다른 결맞음 저하 경로를 해석했다. 예를 들어 그림 3은 자기장에 따라 공명 위치를 표시한 준위 간격 곡선과 셔틀링 후의 단일항 귀환 확률을 함께 보여 준다. [3]

이 장에서는 스핀–밸리 공명의 결합 행렬원소 $M$을 주어진 숫자로 두고 동역학을 분석했다. **그렇다면 이 $M$은 실제로 어떤 미시적 상호작용에서 생겨나며, $E_Z = E_{\mathrm{VS}}$가 만족되는데도 $M = 0$이 되어 스핀이 뒤집히지 않는 경우는 언제일까?** 11장에서는 결합 행렬원소의 미시적 기원을 살펴보고, 네 준위에서 공명하는 두 상태를 골라 정지 양자점의 스핀 이완 핫스폿을 설명한다. 12장에서는 이 두 준위 모형을 이동하는 양자점에 적용한다. 밸리 간격이 낮은 구간 양쪽에서 공명점을 찾고, 한 번 통과할 때의 플립플롭과 두 번 통과할 때의 위상 간섭을 계산한다.

## 이해 확인 (개념 점검)

1. 비대각 결합이 0인 단순 교차($\Delta_\perp = 0$)에서 왼쪽 아래 상태 $A$로 출발하면, 표준 LZ 공식이 $P_{\mathrm{nonad}} = 1$을 준다. 이는 $A$가 $B$로 100% 전이된다는 뜻인가, 아니면 0% 전이된다는 뜻인가? 이유를 설명하라.
2. 복소 궤적의 1차 선형 근사 $\Delta_{\mathrm{int}}(t) \simeq \Delta_\ast + \dot\Delta_\ast (t - t_\ast)$에서 표준 LZ 공식의 두 매개변수 $|\Delta_\perp|$와 $|\alpha|$는 기하학적으로 무엇에 대응하며, 왜 $|\alpha|$에 2배가 붙는가?
3. "낮은 $E_{\mathrm{VS}}$ 지점의 밸리 여기"와 "스핀–밸리 공명($E_Z \approx E_{\mathrm{VS}}$)"에서 각각 어떤 상태들이 혼합되며, 왜 셔틀링 속도 $v$를 높일 때 오류 확률의 증감이 반대로 나타나는가?
4. 실제 Si/SiGe 셔틀링의 전체 전이 확률을 단일 LZ 공식 하나로 계산하면 안 되는 대표적인 이유 네 가지는 무엇인가?

**1번 해설.** $A \to B$ 물리적 전이가 **0%**라는 뜻이다. 결합이 0이면 $A$와 $B$를 섞을 힘이 없어 전자는 직선 $A$를 따라 그대로 직진한다. 교차 전에는 $A$가 아래쪽 에너지 가지였지만 교차 후에는 위쪽 에너지 가지가 되므로, "아래쪽 단열 가지를 이탈해 위쪽 가지로 갔다"는 의미에서 $P_{\mathrm{nonad}} = 1$이 나오는 것이다.

**2번 해설.** $|\Delta_\perp|=|\Delta_\ast|$는 원점에서 국소 직선까지의 거리다. 접선 방향으로 잡은 대각 에너지 두 개의 기울기는 $+|\dot\Delta_\ast|$와 $-|\dot\Delta_\ast|$다. 차이를 미분하면 $|\alpha|=2|\dot\Delta_\ast|$가 된다. 복소평면의 축은 에너지 단위이므로 이 기울기의 단위는 $\mu\mathrm{eV/ns}$다.

**3번 해설.** 낮은 $E_{\mathrm{VS}}$ 지점은 밸리 바닥·들뜬 상태($|g\rangle \leftrightarrow |e\rangle$)가 섞이고, 스핀–밸리 공명은 4준위 곱상태($|\uparrow,g\rangle \leftrightarrow |\downarrow,e\rangle$)가 섞인다. 전자는 아래쪽 단열 곡선($|g\rangle$)을 유지해야 안전하므로 이탈 확률 $P_{\mathrm{nonad}}$가 오류이고(속도가 빠르면 증가), 후자는 원래 스핀 직선 경로($|\uparrow,g\rangle$)를 유지해야 안전하므로 곡선을 따라가는 단열 확률 $1 - P_{\mathrm{nonad}}$가 오류다(속도가 빠르면 억제).

**4번 해설.** (1) 유한한 출발·도착 경계 효과(무한 시간 가정 위반), (2) 연속된 여러 저간격 포켓 사이의 LZS 위상 간섭, (3) 비선형·급격히 휘는 복소 궤적, (4) 높은 궤도 상태 및 스핀–밸리 4준위 동시 혼합 효과 때문이다.

## 계산 연습 문제

**문제 1 (4준위 스핀–밸리 에너지 교차 표 작성).** 외부 자기장에 의한 제만 분열이 $E_Z = 60\,\mu\mathrm{eV}$로 일정한 소자에서, 양자점이 이동하며 밸리 준위 간격이 $E_{\mathrm{VS}} = 90 \to 60 \to 30\,\mu\mathrm{eV}$로 변한다. 스핀–밸리 결합이 없을 때 네 상태 $|\uparrow,e\rangle, |\uparrow,g\rangle, |\downarrow,e\rangle, |\downarrow,g\rangle$의 에너지를 세 위치에서 모두 계산하고, 어떤 두 상태가 교차하는지 확인하라.

**문제 2 (밸리 여기 확률이 정하는 속도 상한).** 어떤 저간격 포켓의 최소 밸리 간격은 $4.0\,\mu\mathrm{eV}$다. 따라서 $|\Delta_\perp|=2.0\,\mu\mathrm{eV}$이고 공간 기울기의 크기는 $1.0\,\mu\mathrm{eV/nm}$다.

**(a)** 셔틀링 속도가 $v = 2.0\,\mathrm{m/s}$일 때와 $10.0\,\mathrm{m/s}$일 때의 스윕률 $|\alpha|$와 표준 LZ 여기 확률 $P_{\mathrm{nonad}}$를 각각 구하라.

**(b)** 표준 LZ 기준으로 밸리 여기 확률을 $1\%$ ($0.01$) 이하로 억제하려면 셔틀링 속도 $v$는 최대 몇 $\mathrm{m/s}$ 이하여야 하는가?

**문제 3 (스핀–밸리 반전 확률이 정하는 속도 하한).** 스핀–밸리 공명 지점($E_Z = E_{\mathrm{VS}}$)에서 두 상태 $\lvert{\uparrow,g}\rangle$와 $\lvert{\downarrow,e}\rangle$를 잇는 결합 행렬원소 크기가 $|M| = 0.20\,\mu\mathrm{eV}$이고, 디튜닝의 공간 기울기가 $|\partial_X(E_Z - E_{\mathrm{VS}})| = 2.5\,\mu\mathrm{eV/nm}$이다.

**(a)** 셔틀링 속도가 $v = 1.0\,\mathrm{m/s}$일 때와 $10.0\,\mathrm{m/s}$일 때의 스핀–밸리 반전 오류 확률 $P_{\mathrm{flip}} = 1 - P_{\mathrm{nonad}}$를 각각 구하라.

**(b)** 반전 오류를 $1\%$ ($0.01$) 이하로 억제하려면 셔틀링 속도 $v$는 최소 몇 $\mathrm{m/s}$ 이상이어야 하는가? 문제 2(b)의 결과와 비교해 단일 일정 속도만으로 두 조건을 동시에 만족할 수 있는지 논하라.

**문제 4 (회전된 복소 직선 궤적의 LZ 매개변수 추출).** 어떤 경로의 국소 선형 근사가 $t_\ast = 1\,\mathrm{ns}$ 부근에서 $\Delta_{\mathrm{int}}(t)=[(3+4i)+(-4+3i)(t-t_\ast)/(1\,\mathrm{ns})]\,\mu\mathrm{eV}$로 주어졌다.

**(a)** $t_\ast = 1\,\mathrm{ns}$가 이 직선 근사에서 원점에 가장 가까운 시각인지 직교 조건 $\operatorname{Re}(\Delta_\ast^*\dot\Delta_\ast) = 0$으로 확인하라.

**(b)** $|\Delta_\perp|$, 최소 밸리 간격 $E_{\mathrm{VS,min}}$, 스윕률 $|\alpha|$, 그리고 표준 LZ 확률 $P_{\mathrm{nonad}}$를 구하라.

**문제 5 (속도 2배 증가가 LZ 지수에 미치는 효과).** 10.3절의 $T = 2\,\mathrm{ns}$ 예시($|\Delta_\perp| = 5\,\mu\mathrm{eV}$, $|\alpha| = 10\,\mu\mathrm{eV/ns}$, $P_{\mathrm{nonad}} \simeq 4.32\times 10^{-11}$)에서 같은 공간 경로를 **실공간 속도만 정확히 2배**로 높여 지나간다고 하자. $|\Delta_\perp|$, $|\alpha|$, 그리고 새 표준 LZ 확률 $P_{\mathrm{nonad}}'$는 각각 얼마가 되는가? 원래 확률과 어떤 수학적 관계(제곱근)가 성립하는지 보여라.

**문제 6 (연속 이중 통과에서의 비간섭 근사 vs LZS 간섭).** 그림 10.5의 이중 포켓 경로에서 단일 포켓 통과 확률이 $P_1 = 0.50$이라고 하자.

**(a)** 두 포켓 사이의 양자 위상을 무시한 비간섭 확률 $P_{\mathrm{incoh}} = P_1(1 - P_1) + (1 - P_1)P_1$은 얼마인가?

**(b)** 실제 양자 진폭 간섭에서는 두 경로의 진폭 크기가 각각 $\sqrt{P_1(1-P_1)}$이고 상대 위상이 $\Phi$일 때 $P_{\mathrm{LZS}} = 4 P_1(1-P_1)\cos^2(\Phi/2)$ 형태를 띤다. $P_1 = 0.50$일 때 $\Phi$에 따라 최종 여기 확률이 가질 수 있는 최솟값과 최댓값은 얼마인가?

### 계산 연습 문제 풀이

**문제 1 풀이.** 각 상태의 스핀 에너지 $\pm E_Z/2$와 밸리 에너지 $\pm E_{\mathrm{VS}}/2$를 더한다. 표의 단위는 모두 $\mu\mathrm{eV}$다.

| $E_{\mathrm{VS}}$ | $\lvert\uparrow,e\rangle$ | $\lvert\uparrow,g\rangle$ | $\lvert\downarrow,e\rangle$ | $\lvert\downarrow,g\rangle$ |
|---:|---:|---:|---:|---:|
| $90$ | $+75$ | $-15$ | $+15$ | $-75$ |
| $60$ | $+60$ | $0$ | $0$ | $-60$ |
| $30$ | $+45$ | $+15$ | $-15$ | $-45$ |

가운데 두 상태 $|\uparrow,g\rangle$와 $|\downarrow,e\rangle$가 $E_{\mathrm{VS}} = E_Z = 60\,\mu\mathrm{eV}$에서 교차한다.

**문제 2 풀이.** $|\alpha|=2v|\partial_X\Delta|$다. $1\,\mathrm{m/s}=1\,\mathrm{nm/ns}$이므로 $u_v=v/(1\,\mathrm{m/s})$로 두면 이 포켓의 스윕률은 $|\alpha|=2u_v\,\mu\mathrm{eV/ns}$다.

**(a)**

- $v = 2.0\,\mathrm{m/s}$ ($|\alpha| = 4.0\,\mu\mathrm{eV/ns}$): $P_{\mathrm{nonad}} = \exp\!\left(-\frac{2\pi \times 4}{0.6582 \times 4.0}\right) = e^{-9.546} \simeq 7.15 \times 10^{-5}$.
- $v = 10.0\,\mathrm{m/s}$ ($|\alpha| = 20.0\,\mu\mathrm{eV/ns}$): $P_{\mathrm{nonad}} = \exp\!\left(-\frac{2\pi \times 4}{0.6582 \times 20.0}\right) = e^{-1.909} \simeq 0.148$ ($14.8\%$).

**(b)** $P_{\mathrm{nonad}}=\exp[-4\pi/(0.6582u_v)]\le 0.01$에 자연로그를 취하면 $\frac{4\pi}{0.6582u_v}\ge\ln 100$이다. 따라서 $u_v\le 4.15$, 실제 속도는 $v\le 4.15\,\mathrm{m/s}$다.

**문제 3 풀이.** $|\alpha_{\mathrm{sv}}|=v|\partial_X(E_Z-E_{\mathrm{VS}})|$다. 속도의 수치를 $u_v=v/(1\,\mathrm{m/s})$로 쓰면 $|\alpha_{\mathrm{sv}}|=2.5u_v\,\mu\mathrm{eV/ns}$다.
**(a)**

- $v = 1.0\,\mathrm{m/s}$ ($|\alpha_{\mathrm{sv}}| = 2.5\,\mu\mathrm{eV/ns}$): $P_{\mathrm{flip}}=1-e^{-0.1527}\simeq0.142$ ($14.2\%$).
- $v = 10.0\,\mathrm{m/s}$ ($|\alpha_{\mathrm{sv}}| = 25.0\,\mu\mathrm{eV/ns}$): $P_{\mathrm{flip}} = 1 - e^{-0.01527} \simeq 0.0152$ ($1.52\%$).

**(b)** $1 - e^{-x} \le 0.01 \implies x \le -\ln(0.99) \simeq 0.01005$. 따라서:
$$
v \ge \frac{2\pi(0.20)^2}{0.6582 \times 2.5 \times 0.01005} \simeq 15.2\,\mathrm{m/s}.
$$
문제 2(b)는 $v \le 4.15\,\mathrm{m/s}$를 요구하고 문제 3(b)는 $v \ge 15.2\,\mathrm{m/s}$를 요구하므로, **일정한 단일 속도만으로는 두 오류를 동시에 $1\%$ 이하로 낮출 수 없다.** 이 모형에서는 서로 다른 위치에 서로 다른 속도를 주는 방법을 검토할 수 있다.

~~~{=latex}
\Needspace{60mm}
~~~

**문제 4 풀이.**

**(a)** $\Delta_\ast = (3+4i)\,\mu\mathrm{eV}$, $\dot\Delta_\ast = (-4+3i)\,\mu\mathrm{eV/ns}$다. 두 복소수의 곱으로 직교 조건을 확인하면 다음과 같다.
$$
\Delta_\ast^* \dot\Delta_\ast = (3-4i)(-4+3i)\,\frac{(\mu\mathrm{eV})^2}{\mathrm{ns}} = 25i\,\frac{(\mu\mathrm{eV})^2}{\mathrm{ns}},\qquad \operatorname{Re}(\Delta_\ast^* \dot\Delta_\ast)=0.
$$
따라서 $t_\ast = 1\,\mathrm{ns}$는 정확한 최단 거리 시각이다.

**(b)** $|\Delta_\perp| = |\Delta_\ast| = \sqrt{3^2 + 4^2} = 5\,\mu\mathrm{eV}$ ($E_{\mathrm{VS,min}} = 10\,\mu\mathrm{eV}$). $|\dot\Delta_\ast| = \sqrt{(-4)^2 + 3^2} = 5\,\mu\mathrm{eV/ns}$이므로 $|\alpha| = 2|\dot\Delta_\ast| = 10\,\mu\mathrm{eV/ns}$다. 따라서 $P_{\mathrm{nonad}} = \exp\!\left(-\frac{2\pi \times 25}{0.6582 \times 10}\right) \simeq 4.32 \times 10^{-11}$로 10.5절에서 계산한 무한 시간 LZ 확률과 같다. 복소평면에서 경로 전체를 일정한 각도로 돌려도 전이 확률은 그대로다.

**문제 5 풀이.** 같은 공간 경로이므로 원점 최단 거리 $|\Delta_\perp| = 5\,\mu\mathrm{eV}$는 그대로다. 속도가 2배가 되면 $|\alpha|$가 $10 \to 20\,\mu\mathrm{eV/ns}$로 2배 커진다. 지수의 크기가 정확히 절반이 되므로:
$$
P_{\mathrm{nonad}}' = \exp\!\left(-\frac{1}{2}\cdot\frac{2\pi|\Delta_\perp|^2}{\hbar|\alpha|}\right) = \sqrt{P_{\mathrm{nonad}}} = \sqrt{4.32\times 10^{-11}} \simeq 6.57 \times 10^{-6}.
$$
속도를 2배만 높였는데도 표준 LZ 확률은 무려 15만 배나 커진다(단, 유한 구간에서는 9장의 슈뢰딩거 적분을 써야 한다).

**문제 6 풀이.**

**(a)** $P_{\mathrm{incoh}} = 2(0.50)(0.50) = 0.50$ ($50\%$).

**(b)** $4 P_1(1 - P_1) = 4(0.50)(0.50) = 1.00$이므로 $P_{\mathrm{LZS}} = \cos^2(\Phi/2)$다. 따라서 상대 위상 $\Phi$에 따라 최솟값 **$0$** ($\Phi = \pi$, 완전 상쇄 간섭)에서 최댓값 **$1$** ($\Phi = 0$, 완전 보강 간섭)까지 전 범위에 걸쳐 변할 수 있다.

### 참고문헌

1. S. N. Shevchenko, S. Ashhab, and F. Nori, *Physics Reports* **492**, 1–30 (2010). Landau–Zener–Stückelberg interferometry. [DOI](https://doi.org/10.1016/j.physrep.2010.03.002)
2. Y. Oda, M. P. Losert, and J. P. Kestner, *Physical Review Letters* **136**, 020802 (2026). 국소 LZ 동역학과 셔틀링 속도 프로파일 제어. [DOI](https://doi.org/10.1103/s624-dvvs)
3. M. Volmer et al., *Nature Communications* **17**, 5448 (2026). 컨베이어 소자에서 저간격 영역과 스핀–밸리 공명 분리 관측. [DOI](https://doi.org/10.1038/s41467-026-74382-5)
4. N. V. Vitanov and B. M. Garraway, *Physical Review A* **53**, 4288–4304 (1996). 유한 시간 Landau–Zener 전이. [DOI](https://doi.org/10.1103/PhysRevA.53.4288)
