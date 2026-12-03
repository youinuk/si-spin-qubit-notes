---
title: "최소 네 준위 모형과 순방향 시뮬레이션"
lang: ko-KR
footer: "실리콘 양자점과 스핀 큐비트  /  14장"
---

# 14장. 최소 네 준위 모형과 순방향 시뮬레이션

양자점을 $10\,\mathrm{nm}$ 옮긴다고 하자. 이동 경로와 자기장, 복소 밸리 결합을 알고 있다면 13장에서 정의한 도착 확률과 스핀 결맞음, 여섯 축 충실도를 어떻게 계산할까? 먼저 각 위치의 네 준위 행렬을 고정 기저에서 구성하고, 경로를 따라 슈뢰딩거 방정식을 시간 순서대로 적분해야 한다. 마지막에는 스핀과 밸리를 함께 읽을지, 밸리를 부분 추적해 스핀만 읽을지 정한다. 이처럼 소자 모형과 준비 상태에서 출발해 관측량을 예측하는 계산을 **순방향 시뮬레이션(forward simulation)**이라고 한다.

하나의 교육용 경로를 정해 기저와 시간 간격을 바꿔도 해가 일치하는지 확인한다. 이어 두 결합의 효과를 비교하고, 위치 오차가 있는 여러 시행을 평균한다. 수치 표와 그림은 함께 제공한 Python 코드로 재현할 수 있다.

## 14.1 네 준위 해밀토니안의 구성 {#sec-minimal-four-level}

고정된 bare-valley 기저에서 상태 벡터의 네 성분을 다음 순서로 고정한다. 바깥 인덱스는 스핀, 안쪽 인덱스는 밸리다. 기저 순서를 비교하려면 [부록 B.1](../../appendices/B/appendixB.ko.md#sec-b-bases), 순서를 바꿔도 스핀 관측량이 보존되는지 확인하려면 [부록 B.5](../../appendices/B/appendixB.ko.md#sec-b-worked)를 보자.

$$
\mathcal B_{\mathrm{fixed}} = \bigl(|\uparrow, +z\rangle,\, |\uparrow, -z\rangle,\, |\downarrow, +z\rangle,\, |\downarrow, -z\rangle\bigr).
$$

스핀의 $\uparrow, \downarrow$는 정해 둔 실험실 축 기준이고, 밸리의 $\pm z$는 실리콘 전도대에서 성장축 `[001]` 의 양방향에 놓인 두 밸리를 뜻한다. 바닥 궤도 한 개만 남긴 최소 네 준위 출발 구조(trial structure)는 다음과 같다.

$$
H_4(X) = H_s(X) \otimes I_v + I_s \otimes H_v(X) + H_{\mathrm{sv}}^{\mathrm{proj}}(X),
$$

$$
H_s(X) = \frac{\mu_B}{2}\,\boldsymbol\sigma \cdot \mathbf g\mathbf B(X),
\qquad
H_v(X) = \begin{pmatrix} 0 & \Delta_{\mathrm{int}}(X) \\ \Delta_{\mathrm{int}}^*(X) & 0 \end{pmatrix}.
$$

여기서 $\mathbf g\mathbf B$는 스핀 축에서 표현한 유효 제만장의 성분이다(단순화한 소자에서는 $\mathbf g = g I$로 둔다). 스핀 전체 또는 밸리 전체에 공통인 에너지 이동은 단일 전자의 내부 상태 확률에 영향을 주지 않아 뺐다. $\Delta_{\mathrm{int}}$는 7장과 똑같이 위쪽 오른쪽 원소에 두며, 이 규약을 뒤집으면 고유벡터와 위상 부호도 함께 바꿔야 한다.

첫 두 항은 각 자유도의 기본 에너지를 정한다. 세 번째 항에는 스핀과 밸리의 상관을 만드는 결합이 들어간다. 실제 소자에서는 고유 스핀–궤도 결합, 자기장 기울기, 궤도 혼합 등이 바닥 궤도에 투영되어 이 항에 기여할 수 있다. 다음 절의 $M$과 $\kappa$는 그중 두 효과를 떼어 살펴보려 고른 교육용 계수다.

| 구성 요소 | 소자 모형을 정할 때 | 이 장의 설정 |
|--------------------------|----------------------------------------|----------------------------------------|
| 밸리 블록 $H_v$ | 이 기저에서 $E_{\mathrm{VS}}=2\lvert\Delta_{\mathrm{int}}\rvert$ [1, 2] | $\Delta_{\mathrm{int}}=(-x+5i)\,\mu\mathrm{eV}$, $x=X/(1\,\mathrm{nm})$ |
| 이동과 제만 항 | 게이트 궤적과 제만 분광으로 제약 | $10\,\mathrm{nm}$ 직선 이동, $E_Z=12\,\mu\mathrm{eV}$ |
| 밸리 결합의 위상 | 무질서 모형 또는 추가 분광 필요 [1, 2] | 9장의 직선 경로, 위상 $90^\circ$ 회전 |
| 투영 결합 | 스핀–궤도 결합과 자기장 기울기 등을 투영 [4, 5] | 종방향 $\kappa=0.10\,\mu\mathrm{eV}$, 플립플롭 $M=0.30\,\mu\mathrm{eV}$ |
| 전하 잡음 | 위치, 전기장, 구속 모양의 변화로 반영 | 공통 위치 오차 $\sigma_X=0.50\,\mathrm{nm}$ |

같은 계면 무질서는 밸리 결합, $M$, 밸리 의존 $g$-인자에 함께 영향을 줄 수 있다. 소자 모형에서 이 계수들을 독립으로 샘플링한다면 그 가정을 명시한다.

이미 밸리 의존 제만 응답을 $H_{\mathrm{sv}}^{\mathrm{proj}}$에 넣었다면 같은 효과를 $H_s$에 중복해 넣지 않는다. 구동 중 높은 궤도 점유가 무시할 수 없을 만큼 커지면 궤도를 추가해야 한다.


## 14.2 교육용 경로 하나를 행렬로 만들기 {#sec-toy-path}

총 통과 시간 $T = 1.2\,\mathrm{ns}$ 동안 양자점을 $X = -5\,\mathrm{nm}$에서 $+5\,\mathrm{nm}$까지 등속 이동($v = 10/1.2 \simeq 8.33\,\mathrm{m/s}$)시킨다. 9장의 복소 직선 경로를 중심이 $X = 0$이 되도록 옮겨 적으면 다음과 같다.

$$
X(t) = \left(-5 + 10\,\frac{t}{T}\right)\mathrm{nm},
\qquad
\Delta_{\mathrm{int}}(X) = \left[-\frac{X}{1\,\mathrm{nm}} + 5i\right]\mu\mathrm{eV},
\qquad
E_{\mathrm{VS}}(X) = 2|\Delta_{\mathrm{int}}(X)|.
$$

밸리 간격이 가장 작은 지점($X = 0$)에서 최소 밸리 간격 $E_{\mathrm{VS}}(0) = 10\,\mu\mathrm{eV}$, 양쪽 끝($X = \pm 5\,\mathrm{nm}$)에서 $E_{\mathrm{VS}} = 2\sqrt{50}\,\mu\mathrm{eV} \simeq 14.14\,\mu\mathrm{eV}$다. 제만 간격을 $E_Z = 12\,\mu\mathrm{eV}$로 택하면 $E_{\mathrm{VS}}(X) = E_Z$, 즉 $2\sqrt{x^2+25} = 12$가 되는 점을 찾는다. 여기서 $x = X/(1\,\mathrm{nm})$는 단위 없는 좌표이고, 식을 풀면 $x^2=11$이다. 이 조건을 만족하는 두 스핀–밸리 공명 위치가 생긴다(그림 14.1).

$$
X_\pm = \pm\sqrt{11}\,\mathrm{nm} \simeq \pm 3.32\,\mathrm{nm}
\qquad
\bigl(t_- \simeq 0.202\,\mathrm{ns},\; t_+ \simeq 0.998\,\mathrm{ns}\bigr).
$$

![**그림 14.1.** (a) 교육용 복소 결합 직선 경로 $\Delta_{\mathrm{int}}(X) = (-X/1\,\mathrm{nm} + 5i)\,\mu\mathrm{eV}$. 갈색 점은 $E_{\mathrm{VS}} = E_Z$가 되는 두 공명 위치다. (b) 실공간 두 교점 사이의 음영은 밸리 간격이 제만 간격보다 작은 구간이다.](figures/path-and-resonances.png){#fig-path-and-resonances}

\Needspace{78mm}

각 위치에서 $H_v$를 대각화한다. 이 장에서는 첫 성분을 양의 실수로 맞춰
$$
U_v(X) = \bigl(|e(X)\rangle,\, |g(X)\rangle\bigr)
= \frac{1}{\sqrt{2}}\begin{pmatrix}
1 & 1\\ e^{-i\phi_v(X)} & -e^{-i\phi_v(X)}
\end{pmatrix},
\qquad \phi_v(X)=\arg\Delta_{\mathrm{int}}(X)
$$
로 쓴다. $U=I_s\otimes U_v$를 적용하면 곱기저가 $(|\uparrow,e\rangle,|\uparrow,g\rangle,|\downarrow,e\rangle,|\downarrow,g\rangle)$ 순으로 정렬된다. $\Sigma=E_Z+E_{\mathrm{VS}}$, $\delta=E_Z-E_{\mathrm{VS}}$라 쓰고, 종방향 계수 $\kappa$와 공명쌍을 잇는 결합 $M$을 배치한다.

$$
H_{\mathrm{prod}}(X) =
\begin{pmatrix}
\Sigma/2 + \kappa & 0 & 0 & 0\\
0 & \delta/2 - \kappa & M & 0\\
0 & M^* & -\delta/2 - \kappa & 0\\
0 & 0 & 0 & -\Sigma/2 + \kappa
\end{pmatrix},
\qquad
H_4(X) = U(X)\,H_{\mathrm{prod}}(X)\,U^\dagger(X).
$$

여기서는 $\kappa = 0.10\,\mu\mathrm{eV}$와 $M = 0.30\,\mu\mathrm{eV}$를 일정하게 두었다. $M$을 실수 상수로 둔 것은 위 식의 기저 위상 규약에서 정한 모형이다. $|g\rangle$와 $|e\rangle$에 각각 $e^{i\chi_g(X)}$, $e^{i\chi_e(X)}$를 곱해 기저를 바꾸면 같은 물리적 결합은 $M\mapsto e^{i(\chi_e-\chi_g)}M$으로 적어야 한다.

- $|\uparrow, g\rangle$와 $|\downarrow, e\rangle$에 모두 $-\kappa$가 똑같이 더해지므로 이 예의 공명 위치($\delta = 0$)는 바뀌지 않는다.
- 반면 같은 밸리 안의 스핀 제만 간격은 들뜬 밸리 $|e\rangle$에서 $E_Z + 2\kappa = 12.2\,\mu\mathrm{eV}$, 바닥 밸리 $|g\rangle$에서 $E_Z - 2\kappa = 11.8\,\mu\mathrm{eV}$로 달라져 두 밸리 경로 사이에 스핀 위상차를 만든다.
- 공명쌍의 최소 간격은 $2|M|=0.60\,\mu\mathrm{eV}$다. 밸리 위상도 변하므로 시간 진화는 네 성분을 모두 남겨 푼다.




## 14.3 시간 전진, 기저 변환 검산 및 수렴 확인 {#sec-time-propagation}

### 고정 기저와 이동 기저에서 얻은 해 비교

첫 번째 계산에서는 고정 bare-valley 기저에서 $i\hbar\dot\Psi(t) = H_4(X(t))\Psi(t)$를 직접 적분한다. 이 장의 단위에서는 $\hbar = 0.6582119569\,\mu\mathrm{eV\cdot ns}$다. 출발점에서 밸리 바닥 상태를 준비한 두 직교 스핀 입력 $|\uparrow, g_i\rangle$와 $|\downarrow, g_i\rangle$를 열벡터로 나란히 적분하면, 임의의 스핀 중첩($|\pm x\rangle, |\pm y\rangle$ 등)의 최종 상태는 이 두 열의 선형 결합으로 즉시 얻을 수 있다. **고정 기저의 $H_4$에는 기저 회전항을 절대 별도로 더하지 않는다.**

두 번째 계산에서는 $\Psi(t) = U(t)\mathbf c(t)$로 변환한 이동 곱기저 방정식을 푼다. 9.4절에서 유도했듯 곱의 미분법 때문에 기저 변환항 $-i\hbar U^\dagger \dot U$가 나타난다.

$$
i\hbar\dot{\mathbf c}(t) = \bigl[H_{\mathrm{prod}}(X(t)) - i\hbar U^\dagger(t)\dot U(t)\bigr]\mathbf c(t),
\qquad
-i\hbar U^\dagger\dot U = -\frac{\hbar\dot\phi_v}{2}\,I_s \otimes \begin{pmatrix} 1 & -1 \\ -1 & 1 \end{pmatrix}.
$$

스핀 축은 고정되어 있고 밸리 위상만 $\dot\phi_v = \operatorname{Im}(\Delta_{\mathrm{int}}^*\dot\Delta_{\mathrm{int}})/|\Delta_{\mathrm{int}}|^2$로 변하므로, 이 기저 변환항은 같은 스핀 안에서 $|e\rangle$와 $|g\rangle$를 연결한다. 두 계산을 동일한 기저로 돌려 성분별로 비교한 최대 차이는 적응형 `DOP853` 적분기(`rtol=1e-11, atol=1e-12`)에서 도착 시점에 약 $7.6\times 10^{-12}$다. 도착 상태 두 열의 노름과 내적이 이상적인 값에서 벗어난 정도는 최대 $6.1\times10^{-12}$였다. 이 값들은 두 표현의 구현이 일치하는지 확인하는 수치 기준이다.

### 중점 전진법으로 시간 간격 확인

적응형 ODE 적분과 별도로, 시간 구간 $[0, T]$를 $N$등분해 각 구간 중점 $t_{j+1/2}$에서 행렬을 평가하고 유니터리 행렬 지수 $\exp[-i H_4(t_{j+1/2})\Delta t/\hbar]$를 차례로 곱하는 방식(중점 규칙, midpoint rule)을 구현했다. [6] 중점 행렬이 에르미트이므로 각 단계의 지수 행렬은 유니터리이며, 실제 계산에서도 노름 오차는 부동소수점 반올림 수준이다. **그러나 노름이 1이라고 해서 도착 확률이 정확한 것은 아니므로**, $\Delta t$를 반으로 줄이며 최종 관측량의 수렴을 반드시 따로 확인해야 한다(그림 14.2(b)).

\Needspace{55mm}

| 시간 구간 수 $N$ | 시간 간격 $\Delta t$ ($\mathrm{ns}$) | 도착 관측량 6종의 최대 절대 차이 | 직전 대비 오차 감소 비 |
|---:|---:|---:|---:|
| $40$ | $0.03000$ | $1.97 \times 10^{-4}$ | — |
| $80$ | $0.01500$ | $4.91 \times 10^{-5}$ | $4.02\times$ |
| $160$ | $0.00750$ | $1.23 \times 10^{-5}$ | $4.00\times$ |
| $320$ | $0.00375$ | $3.06 \times 10^{-6}$ | $4.00\times$ |

오차의 기준은 적응형 적분으로 얻은 도착 관측량이다. 시간 간격을 절반으로 줄일 때 차이가 약 $1/4$로 감소하므로, 이 구간에서 중점 전진법의 2차 수렴($O(\Delta t^2)$)을 확인할 수 있다.

![**그림 14.2.** (a) 기준 경로에서 $|\uparrow, g\rangle$ 입력으로 출발했을 때 이동 중 순간 밸리 고유기저로 읽은 세 점유율 $P_e, P_\downarrow, P_{\downarrow,e}$(회색 세로선은 두 공명 시각 $t_\pm$). (b) 중점 유니터리 전진에서 시간 간격 $\Delta t$를 줄였을 때 기준 적분 대비 도착 관측량 최대 오차의 $O(\Delta t^2)$ 수렴.](figures/populations-and-convergence.png){#fig-populations-and-convergence}


\clearpage

## 14.4 도착 관측량에 두 결합이 미치는 영향 {#sec-observables-and-ablation}

도착 위치 $X_f = +5\,\mathrm{nm}$에서 13장의 정의대로 $|\uparrow, g_i\rangle$ 입력의 세 점유율($P_e, P_\downarrow, P_{\downarrow,e}$), $|+x, g_i\rangle$ 입력의 스핀 결맞음($C_{xy}$), 그리고 여섯 블로흐 축 평균 충실도(보정 전 $F_{\mathrm{avg}}$ 및 미리 아는 공통 제만 회전 $R_z(E_Z T/\hbar)$ 역회전 후 $F_{\mathrm{cal}}$)를 계산했다. 제만 보정은 모든 입력에 같은 $R_z(-E_ZT/\hbar)$를 적용한다. 표에서 종방향 항을 켜면 $\kappa=0.10\,\mu\mathrm{eV}$, 플립플롭 항을 켜면 $M=0.30\,\mu\mathrm{eV}$다. 마지막 행에는 두 항을 켜고 위치 잡음을 평균한 결과를 실었다.

\Needspace{62mm}

| 결합 조건 | $P_e$ | $P_\downarrow$ | $P_{\downarrow,e}$ | $C_{xy}$ | 보정 전 $F_{\mathrm{avg}}$ | 제만 보정 후 $F_{\mathrm{cal}}$ |
|-----------------------------------|---------:|---------:|------------:|---------:|-----------------:|-----------------:|
| 분리 극한 | $0.00093$ | $0$ | $0$ | $1.00000$ | $0.33549$ | $1.00000$ |
| 종방향만 | $0.00114$ | $0$ | $0$ | $0.99991$ | $0.37055$ | $0.97823$ |
| 플립플롭만 | $0.18805$ | $0.18732$ | $0.18726$ | $0.90146$ | $0.33510$ | $0.93490$ |
| 두 결합 모두 | $0.18825$ | $0.18732$ | $0.18726$ | $0.90687$ | $0.35806$ | $0.92413$ |
| 두 결합과 위치 잡음 | $0.19075$ | $0.18974$ | $0.18968$ | $0.90546$ | $0.35841$ | $0.92304$ |

계산에서는 도착 곱기저의 진폭을 스핀별 두 행, 밸리별 두 열에 놓는다. 이 $2\times 2$ 배열을 $A$라고 쓰면 스핀 축소 밀도행렬은 $\rho_s=AA^\dagger$다. 같은 밸리 열 안에서 아래 스핀 진폭과 위 스핀 진폭의 복소켤레를 곱한 뒤 두 열의 기여를 더하는 것이 13.2절의 부분 추적이다. 이 행렬에서 $C_{xy}$를 읽고, 각 입력에 대한 목표 상태와의 겹침으로 충실도를 구한다.

1. **분리 극한 ($M = \kappa = 0$):** 스핀과 밸리가 완벽히 분리된다. 밸리 위상 회전 때문에 작은 밸리 여기($P_e = 0.00093$)는 남지만 스핀은 밸리와 얽히지 않고 제만 회전($\theta_Z = E_Z T/\hbar \simeq 21.88\,\mathrm{rad}$)만 수행한다. 따라서 $C_{xy} = 1$이며, 제만 역회전을 적용하면 $F_{\mathrm{cal}} = 1$로 완벽히 복구된다(보정 전 $0.33549$는 단순히 $\cos\theta_Z \simeq -0.9935$인 결정론적 회전 오차다).
2. **종방향만 켠 대조군 ($M = 0, \kappa = 0.10\,\mu\mathrm{eV}$):** 이 경우 전체 행렬이 $\sigma_z\otimes I_v$와 교환하므로 **스핀 반전이 정확히 $0$ ($P_\downarrow = P_{\downarrow,e} = 0$)**이다. 이 모형에서 두 스핀 분기의 밸리 상태는 거의 겹치므로 $C_{xy}=0.99991$이다. 다만 바닥 밸리의 실제 제만 간격이 $E_Z - 2\kappa = 11.8\,\mu\mathrm{eV}$로 바뀌어 bare $E_Z$ 기준 보정 뒤에 $-2\kappa T/\hbar \simeq -0.365\,\mathrm{rad}$의 위상 오차가 남으므로 $F_{\mathrm{cal}}$이 $0.97823$으로 내려온다. 이 순수 위상 감쇠 채널에서 전달 위상까지 교정하면 평균 충실도는 약 $0.99997$이다. 처음 보정 뒤 남은 오차의 대부분이 공통 위상에서 왔음을 알 수 있다.
3. **횡방향 결합 $M = 0.30\,\mu\mathrm{eV}$를 켠 경우 (기준 경로):** 두 공명점을 지나며 스핀과 밸리의 점유율이 함께 바뀐다. 양쪽 교차에서 생긴 전이 진폭이 같은 끝 상태에 더해질 수 있으므로, 경로 전체를 적분하면 $P_{\downarrow,e} = 0.18726$, $P_\downarrow = 0.18732$, $P_e = 0.18825$가 된다. $P_e-P_{\downarrow,e}\simeq0.00098$은 도착점의 $|\uparrow,e\rangle$ 점유율이다.

![**그림 14.3.** 14.4절의 네 가지 결합 조건($T = 1.2\,\mathrm{ns}$). (a) 오직 횡방향 결합 $M \neq 0$이 켜질 때만 스핀 반전($P_\downarrow, P_{\downarrow,e}$)이 발생한다. (b) 종방향 결합 $\kappa$는 바닥 밸리의 제만 간격을 $E_Z-2\kappa$로 옮겨, $E_Z$만 보정했을 때의 $F_{\mathrm{cal}}$을 낮춘다.](figures/ablation-comparison.png){#fig-ablation-comparison}


\clearpage

## 14.5 잡음을 넣을 때 어느 결과를 평균하는가 {#sec-noise-averaging}

제어 잡음의 첫 예로, 한 시행 내내 일정한 위치 오차 $\xi_X$가 여러 시행에서 평균 $0$, 표준편차 $\sigma_X = 0.50\,\mathrm{nm}$인 가우스 분포를 따른다고 가정하자. 매 시행은 $X(t) + \xi_X$로 이동하며, 이 예에서는 준비와 밸리 사영도 실제 시작점·도착점을 기준으로 삼았다(판독점이 고정된 실험이라면 판독점 이동 펄스를 별도로 포함한다).

같은 위치 오차 $\xi_X$는 그 위치에 정의된 모든 공간 프로파일에 공동으로 적용한다(이 예에서는 $E_Z, M, \kappa$를 상수로 두고, $\Delta_{\mathrm{int}}$의 위치 변화와 그에 따른 밸리 기저 변화를 반영한다). 이 모형에는 스핀·밸리 에너지 이완($T_1, T_{1,v}$)을 넣지 않았으며, 소산을 포함하려면 환경 결합률과 마스터 방정식(린드블라드 방정식 등)을 별도로 지정해야 한다.

### 평균의 순서: 밀도행렬 $\bar\rho_s$ 먼저, 비선형 길이 $C_{xy}$ 나중

실제 실험에서 매 시행마다 어떤 잡음값 $\xi_X$가 걸렸는지 알 수 없으므로, **각 시행의 축소 스핀 밀도행렬을 먼저 앙상블 평균**한 뒤 비선형 관측량인 결맞음 크기를 계산해야 한다.

$$
\bar\rho_s = \mathbb E[\rho_s(\xi_X)],
\qquad
C_{xy} = 2\bigl|(\bar\rho_s)_{\downarrow\uparrow}\bigr|.
$$

고정 목표에 대한 상태 충실도 $F=\langle\psi_{\mathrm{tar}}|\rho_s|\psi_{\mathrm{tar}}\rangle$와 고정 스핀 축에서의 $P_\downarrow$는 선형이므로 시행별 값부터 평균해도 된다. 밸리 사영 $P_e$에는 실제 도착 위치에 따라 다른 사영 연산자가 쓰인다. 따라서 각 시행의 실제 도착 기저에서 $P_e$를 구한 뒤 평균한다. 모든 시행에는 공통 제만 역회전 $R_z(-E_ZT/\hbar)$를 적용한다. 시행별 위치를 따로 측정해 조건부로 보정하는 실험이라면 그 정보와 제어 절차까지 모형에 들어가야 한다.

- **왜 길이를 먼저 평균하면 틀리는가?** 두 시행의 최종 상태가 절반씩 $|+x\rangle$와 $|-x\rangle$라면 각 시행의 적도 벡터 길이는 둘 다 $1$이므로 길이를 먼저 평균하면 $1$이 나온다. 그러나 어느 시행인지 모를 때 실제 앙상블 밀도행렬은 완전 혼합 상태 $\bar\rho_s = I_s/2$이고 진짜 결맞음은 $C_{xy} = 0$이다. 이 차이는 적분 정밀도를 아무리 높여도 평균 순서를 바로잡지 않으면 사라지지 않는다.
- **수치 구적법 검증:** 14.4절 표의 위치 잡음 평균은 가우스–에르미트(Gauss–Hermite) 구적법으로 계산했다. 구적점 16개와 24개를 비교했을 때 표의 모든 관측량 차이가 $10^{-13}$ 미만(충분히 수렴)임을 확인했다. 몬테카를로 표본 추출을 쓸 때는 난수 시드 변화와 표본 수 증가에 따른 통계 오차를 별도로 점검한다.

![**그림 14.4.** (a) 위치 오차 $\xi_X \in [-1, 1]\,\mathrm{nm}$에 따른 시행별 적도 스핀 벡터(회색 원)와 $\sigma_X = 0.50\,\mathrm{nm}$ 가우스 평균 밀도행렬 $\bar\rho_s$의 벡터(갈색 ×). (b) 위치 잡음 표준편차 $\sigma_X$에 따른 앙상블 $C_{xy}$와 제만 보정 후 $F_{\mathrm{cal}}$.](figures/noise-averaging.png){#fig-noise-averaging}


\clearpage

## 14.6 다섯 단계 검증 로드맵과 핵심 문헌의 적용 경계 {#sec-five-stage-roadmap}

검증은 결과를 미리 알 수 있는 경우부터 시작한다. 틀렸을 때 문제가 밸리 블록, 스핀 결합, 관측량 계산 중 어디에서 생겼는지 좁혀 갈 수 있다(그림 14.5).

1. **1단계 — 정적·고정위상 2준위 밸리 검증:** $\Delta_{\mathrm{int}} = 5i\,\mu\mathrm{eV}$에서 고유에너지가 정확히 $\pm 5\,\mu\mathrm{eV}$ ($E_{\mathrm{VS}} = 2|\Delta|$)인지 확인한다. 또한 크기는 크게 변하되 위상이 고정된 경로(예: $\Delta(t) = [50 - 45\sin(\pi t/T)]e^{i\pi/4}\,\mu\mathrm{eV}$, $E_{\mathrm{VS}}: 100 \to 10 \to 100\,\mu\mathrm{eV}$)에서 최종 밸리 여기가 $P_e < 10^{-12}$인지 점검한다. 이 경로는 시간 내내 같은 고유벡터를 가지므로 정확한 여기 확률은 0이다. 수치 결과가 허용오차보다 크면 고유벡터 정렬, 초기화와 기저 변환부터 확인한다.
2. **2단계 — 회전하는 밸리와 단일 교차 검증:** 9장의 유한 직선 경로를 $T = 2\,\mathrm{ns}$로 지나면 $P_e = 5.30194\times 10^{-4}$가 재현되는지 확인한다. 별도의 선형 교차 $\delta(t)=\alpha t$에서 $\alpha=5\,\mu\mathrm{eV/ns}$, 비대각 결합 $1\,\mu\mathrm{eV}$, $t=-35$에서 $+35\,\mathrm{ns}$를 택하면 디아바틱 유지 확률은 $0.15475$다. 같은 기울기의 무한 시간 LZ 값은 $0.14820$이다.
3. **3단계 — 네 준위 공명쌍과 대조군·기저 동등성 검증:** 대조군 A(종방향 $\kappa$만 켬)에서 $E_Z = E_{\mathrm{VS}}$에 회피 교차가 열리지 않고 $P_\downarrow = 0$인지, 대조군 B(횡방향 $M \neq 0$)에서 최소 간격이 정확히 $2|M|$이고 12장의 밸리 위상이 고정된 포물선 경로($v=1.0\,\mathrm{m/s}$)에서 4준위와 고립 2준위 블록의 $P_B = 0.4169573$이 일치하는지 확인한다. 위상이 변하는 14.2절 경로에서는 14.3절의 도착 진폭 비교도 시행한다.
4. **4단계 — 관측량 구분과 기준 회전 검증:** 14.4절 표처럼 $P_e, P_\downarrow, C_{xy}, F_{\mathrm{avg}}, F_{\mathrm{cal}}$을 동시 추출하고, $M = \kappa = 0$ 극한에서 $P_e > 0$이어도 $C_{xy} = 1, F_{\mathrm{cal}} = 1$이 복원되는지 확인한다. $T_1$, 판독 대비, 포스트선택을 넣으면 비교 대상 물리량이 바뀐다.
5. **5단계 — 잡음 평균과 소자 모형 경계 검증:** 밀도행렬 평균과 구적법 수렴을 확인한다. 그다음 실제 소자에 적용할 때는 밸리 위상, 투영 결합, 잡음과 판독 모형을 독립적인 실험 자료나 미시 계산으로 제약한다.

![**그림 14.5.** 4준위 셔틀링 시뮬레이터의 5단계 검증 로드맵. 해석적으로 확인할 수 있는 경우에서 시작해 기저와 관측량을 점검하고, 마지막에 잡음 평균과 소자 입력을 검증한다.](figures/validation-roadmap.png){#fig-validation-roadmap}

\Needspace{120mm}

### 핵심 문헌과 적용 범위

같은 밸리 간격에서도 전이 확률이 달라지는 이유를 찾을 때는 Lima와 Burkard의 모형을, 실제 소자에서 밸리 간격과 귀환 신호가 어떻게 연결되는지 볼 때는 Volmer 등의 실험을 참조할 수 있다.

| 핵심 문헌 | 1줄 핵심 결과 | 후속 계산에 필요한 정보 |
|-----------------------------|-------------------------------------|----------------------------------------|
| **Losert et al. (2024)** *PRX Quantum* [1] | 합금 무질서 $\to$ 공간 상관 복소 $\Delta_{\mathrm{int}}(X)$ 지형 $\to$ 저간격·위상 회전 유발 밸리 여기 | 스핀–밸리 결합의 투영 모형 |
| **Lima & Burkard (2025)** *PRB* [7] | $E_{\mathrm{VS}}(t)$가 같아도 고유벡터 위상 경로가 다르면 전이 확률이 달라짐 | 고유벡터의 위치 의존성 |
| **Oda et al. (2026)** *PRL* [3] | 저간격 포켓의 국소 LZ 동역학 기반 속도 제어로 밸리 여기 및 후속 스핀 위상 확산 억제 | 새 소자의 경로, 잡음, 속도 범위 |
| **Hosseinkhani & Burkard (2021, 2022)** *PRB* [4, 5] | 계면 단차가 밸리 간 쌍극자를 만들고 합성 SOC·고유 SOC가 간섭해 $T_1$·EDSR 결정 | 기울기 방향과 계면 구조 |
| **Huang & Hu (2014)** *PRB* [8] | 스핀–밸리 혼합 $+$ 전기적 잡음이 공명에서 자연스럽게 $T_1$ 핫스폿 형성 | 잡음 스펙트럼과 환경 결합 |
| **Künne et al. (2024)** *Nat. Commun.* [9] | SpinBus 설계에서 복소 밸리 항과 종방향 밸리 의존 스핀 분열($\sigma_z\tau_j$) 도입 | 장치별 자기장과 밸리 의존 제만 응답 |
| **Volmer et al. (2026)** *Nat. Commun.* [2] | Si/SiGe 컨베이어에서 $E_{\mathrm{VS}}$ 지도($1.5\text{--}200\,\mu\mathrm{eV}$)와 스핀 결맞음 공명 신호 측정 | 위상과 결합의 추가 측정 |
| **Salamone et al. (2026)** *PRB* [10] | 2-band $\mathbf k\cdot\mathbf p$로 tight-binding과 견줄 $E_{\mathrm{VS}}$, 밸리–궤도 혼합, 밸리 간 쌍극자 산출 | 계면과 구속 조건, 모형 검증 |


\clearpage

## 이해 확인 (개념 점검) {#sec-concept-check}

1. 14.1절의 최소 네 준위 출발 구조 $H_4(X) = H_s \otimes I_v + I_s \otimes H_v + H_{\mathrm{sv}}^{\mathrm{proj}}$를 채택했다는 사실만으로 "소자의 표준 해밀토니안이 완성되었다"고 말할 수 없는 이유는 무엇인가?
2. 중점 유니터리 전진($\exp[-i H_4(t_{j+1/2})\Delta t/\hbar]$)은 모든 단계에서 상태 노름 $\|\Psi\| = 1$을 정확히 보존한다. 그렇다면 노름 확인만으로 시간 적분 정확도를 보장할 수 있는가?
3. 14.4절의 결합을 비교한 표에서 종방향 결합만 켠 경우($M = 0, \kappa = 0.10\,\mu\mathrm{eV}$) 스핀 반전은 $0$이고 $C_{xy} = 0.99991$인데도 bare 제만 보정 후 충실도 $F_{\mathrm{cal}}$은 왜 $1.000$이 아니라 $0.978$로 내려가는가?
4. 위치 잡음이 있는 여러 시행을 평균할 때, 시행별 적도 벡터 길이 $C_{xy}(\xi_X)$를 먼저 구해 평균하면 안 되고 밀도행렬 $\bar\rho_s = \mathbb E[\rho_s]$를 먼저 평균해야 하는 물리적 이유는 무엇인가?

## 계산 연습 문제 {#sec-exercises}

**문제 1 (가운데 블록의 고유에너지 간격).** 기준 경로($E_Z = 12\,\mu\mathrm{eV}, M = 0.30\,\mu\mathrm{eV}, \kappa = 0.10\,\mu\mathrm{eV}$)의 중앙 $X = 0$ ($E_{\mathrm{VS}} = 10\,\mu\mathrm{eV}$)에서 가운데 두 상태 $A = |\uparrow, g\rangle$와 $B = |\downarrow, e\rangle$의 대각 원소와, 결합 $M$을 포함한 두 준위 고유 간격을 구하라.

**문제 2 (이동 기저 회전항 $\hbar|\dot\phi_v|/2$의 크기와 연결 대상).** 기준 경로($T = 1.2\,\mathrm{ns}$, $\Delta_{\mathrm{int}}(X) = [-X/1\,\mathrm{nm} + 5i]\,\mu\mathrm{eV}$)의 밸리 간격이 가장 작은 지점 $X = 0$에서 위상 회전율 $\dot\phi_v$와 이동 기저의 밸리 비대각 결합 $\hbar|\dot\phi_v|/2$를 구하라. 이 항과 스핀–밸리 행렬원소 $M$은 각각 어떤 상태를 연결하는가?

**문제 3 (앙상블 결맞음·충실도와 잘못된 길이 평균의 대비).** 위상 보정 뒤 각 시행의 스핀 상태가 확률 $0.8$로 $|+x\rangle$, 확률 $0.2$로 $|-x\rangle$라고 하자.
(a) 올바른 밀도행렬 평균 $\bar\rho_s$에서 스핀 결맞음 $C_{xy}$와 목표 $|+x\rangle$에 대한 상태 충실도 $F$를 구하라.
(b) 시행별 길이를 먼저 평균하는 잘못된 계산을 하면 $C_{xy}$가 얼마로 나오며, (a)의 두 숫자만으로 평균 게이트 충실도 $F_{\mathrm{avg}}$를 정할 수 있는지 설명하라.

**문제 4 (제만 간격 변화에 따른 공명 위치와 공간 기울기).** 14.2절의 복소 결합 경로 $\Delta_{\mathrm{int}}(X) = (-X/1\,\mathrm{nm} + 5i)\,\mu\mathrm{eV}$에서 외부 자기장을 조금 높여 $E_Z = 13\,\mu\mathrm{eV}$로 바꾸었다.
(a) 새 공명 위치 $X_\pm$와 그 지점의 공간 기울기 $|\partial_X \delta|$를 구하라(힌트: $x=X/(1\,\mathrm{nm})$를 써서 $E_{\mathrm{VS}}=2\sqrt{x^2+25}\,\mu\mathrm{eV}$를 미분한다).
(b) 종방향 결합 $\kappa\,\sigma_z\otimes\tau_z^{\mathrm{eig}}$를 $0.10\,\mu\mathrm{eV}$에서 $0.50\,\mu\mathrm{eV}$로 키워도 $X_\pm$가 움직이지 않는 이유를 설명하라.

**문제 5 (중점 규칙의 2차 수렴 예측과 목표 정밀도 구간 수).** 14.3절 표에서 $N = 40$ ($\Delta t = 0.030\,\mathrm{ns}$)일 때 중점 유니터리 전진의 관측량 최대 오차가 $1.97\times 10^{-4}$였다.
(a) $O(\Delta t^2)$ 수렴 법칙을 이용해 $N = 160$일 때의 오차를 예측하고 14.3절 표와 비교하라.
(b) 관측량 오차를 $1.0\times 10^{-6}$ 미만으로 낮추기 위해 필요한 구간 수 $N$을 어림하라. 추정값 부근에서 직접 계산한 결과와 비교해 보라.

**문제 6 (분리 극한 $M = \kappa = 0$에서 보정 전 충실도가 $0.3355$인 이유).** 14.4절 표의 분리 극한($M = \kappa = 0$)에서는 스핀 결맞음이 $C_{xy} = 1.000$인데도 보정 전 6축 평균 충실도가 $0.3355$까지 떨어진다. $E_Z = 12\,\mu\mathrm{eV}$, $T = 1.2\,\mathrm{ns}$, $\hbar = 0.65821\,\mu\mathrm{eV\cdot ns}$를 이용해 누적 제만 회전각 $\theta_Z = E_Z T/\hbar$와 $\cos\theta_Z$를 구하고, 6축 평균 충실도 $0.3355$를 직접 유도하라.


\clearpage

### 이해 확인 해설

**1번 해설.** 스핀과 밸리의 기본 블록을 고르더라도 실제 소자의 $\Delta_{\mathrm{int}}(X)$ 위상 경로, 미시 투영 연산자 $H_{\mathrm{sv}}^{\mathrm{proj}}(X)$의 구체적 성분, 동일 계면 무질서에 의한 $\Delta$–$M$–$g_v$ 상관관계, 그리고 전하 잡음의 물리적 작용은 미시적 계산이나 실험으로 별도로 정해야 한다.

**2번 해설.** 아니다. 에르미트 행렬의 지수 연산자는 $\Delta t$가 아무리 커도 항상 유니터리여서 노름을 1로 유지하지만, $\Delta t$가 크면 시간 구간 안에서 해밀토니안이 변하는 효과를 놓쳐 도착 확률과 위상이 틀어진다. 따라서 $\Delta t$를 절반씩 줄이며 최종 관측량의 $O(\Delta t^2)$ 수렴을 따로 확인해야 한다.

**3번 해설.** 종방향 항 $\kappa\,\sigma_z\otimes\tau_z^{\mathrm{eig}}$은 스핀 점유율을 보존하면서 바닥 밸리 $|g\rangle$의 제만 간격을 $E_Z - 2\kappa = 11.8\,\mu\mathrm{eV}$로 바꾼다. 따라서 bare $E_Z = 12.0\,\mu\mathrm{eV}$ 기준으로만 역회전하면 $-2\kappa T/\hbar \simeq -0.365\,\mathrm{rad}$의 결정론적 위상 차가 남아 $F_{\mathrm{cal}}$이 내려간다.

**4번 해설.** 실험에서는 매 시행마다 어떤 잡음 $\xi_X$가 발생했는지 알 수 없으므로, 최종 스핀 상태는 각 시행 밀도행렬의 혼합 $\bar\rho_s = \mathbb E[\rho_s]$로 기술된다. 서로 반대 방향을 가리키는 두 순수 상태($|+x\rangle, |-x\rangle$)의 길이를 먼저 평균하면 $1$이 나오지만 실제 앙상블 결맞음은 상쇄되어 $0$이기 때문이다.

\Needspace{43mm}

### 계산 연습 문제 풀이

**문제 1 풀이.**

$X = 0$에서 $\delta = E_Z - E_{\mathrm{VS}} = 12 - 10 = +2.0\,\mu\mathrm{eV}$이므로 $\kappa$ 항을 더하기 전 두 대각 원소는 $\pm\delta/2 = \pm 1.0\,\mu\mathrm{eV}$다. 양쪽에서 $\kappa = 0.10\,\mu\mathrm{eV}$를 빼면 $A$는 $+0.90\,\mu\mathrm{eV}$, $B$는 $-1.10\,\mu\mathrm{eV}$가 된다. 두 대각 원소의 차는 여전히 $2.0\,\mu\mathrm{eV}$이며, 결합 $M = 0.30\,\mu\mathrm{eV}$를 포함한 고유 간격은 $\sqrt{(2.0)^2 + 4(0.30)^2} = \sqrt{4.36} \simeq 2.088\,\mu\mathrm{eV}$다.

**문제 2 풀이.**

중앙 $X = 0$에서 $\Delta_{\mathrm{int}} = 5i\,\mu\mathrm{eV}$ ($|\Delta_{\mathrm{int}}|^2 = 25\,(\mu\mathrm{eV})^2$)이고, $\dot\Delta_{\mathrm{int}} = -(10\,\mu\mathrm{eV})/T$다. 따라서 $\operatorname{Im}(\Delta_{\mathrm{int}}^*\dot\Delta_{\mathrm{int}}) = 50\,(\mu\mathrm{eV})^2/T$다. $T = 1.2\,\mathrm{ns}$를 대입하면:
$$
\dot\phi_v = \frac{50}{25 \times 1.2} \simeq 1.667\,\mathrm{rad/ns},
\qquad
\frac{\hbar|\dot\phi_v|}{2} = \frac{0.6582 \times 1.667}{2} \simeq 0.549\,\mu\mathrm{eV}.
$$
기저 회전항은 **같은 스핀 안에서** $|e\rangle$와 $|g\rangle$를 연결하고, $M$은 **스핀과 밸리를 함께 바꾸는** $|\uparrow, g\rangle$와 $|\downarrow, e\rangle$를 연결한다.

**문제 3 풀이.**

(a) 평균 블로흐 벡터의 $x$성분은 $r_x = 0.8(+1) + 0.2(-1) = 0.60$이다. 따라서 $C_{xy} = 0.60$, 목표 $|+x\rangle$에 대한 상태 충실도는 $F = (1 + 0.60)/2 = 0.80$이다.

(b) 각 시행의 길이는 둘 다 $1$이므로 길이를 먼저 평균하면 잘못된 값 $1.00$이 나온다. 또한 (a)의 결과는 $|+x\rangle$ 한 입력의 결과이므로, 이 한 입력만으로 채널의 평균 게이트 충실도는 정해지지 않는다. 13.3절의 여섯 축 평균을 쓰려면 나머지 다섯 입력도 시험한다.

\Needspace{49mm}

**문제 4 풀이.**

(a) $x=X/(1\,\mathrm{nm})$로 두면 $2\sqrt{x^2+25}=13$이고, 따라서 $X_\pm=\pm\sqrt{17.25}\,\mathrm{nm}\simeq\pm4.15\,\mathrm{nm}$다. $E_Z$는 일정하므로 $|\partial_X\delta|=|\partial_X E_{\mathrm{VS}}|$다. 이 지점에서 $|\partial_X E_{\mathrm{VS}}|=(4\sqrt{17.25}/13)\,\mu\mathrm{eV/nm}\simeq1.28\,\mu\mathrm{eV/nm}$를 얻는다.

(b) $H_{\mathrm{prod}}$에서 $\kappa$는 $|\uparrow, g\rangle$와 $|\downarrow, e\rangle$ 두 대각 원소에서 똑같이 $-\kappa$만큼 빼므로, 두 원소의 차이 $\delta_{\mathrm{eff}} = (\delta/2 - \kappa) - (-\delta/2 - \kappa) = \delta$에서 $\kappa$가 완벽히 상쇄되어 공명 위치가 변하지 않는다.

\Needspace{44mm}

**문제 5 풀이.**

(a) 구간 수 $N$을 $4$배($40 \to 160$) 늘리면 $\Delta t$가 $1/4$이 되므로 $O(\Delta t^2)$ 오차는 $1/16$로 줄어 $1.97\times 10^{-4} / 16 \simeq 1.23\times 10^{-5}$가 되며, 14.3절 표의 실제 값과 제시한 유효숫자까지 일치한다.

(b) $1.97\times 10^{-4}\,(40/N)^2 < 1.0\times 10^{-6} \implies N > 40\sqrt{197} \simeq 561.4$. 이 추정으로는 $N\simeq 562$이다. 실제로 $N=559$에서 차이는 $1.0033\times10^{-6}$, $N=560$에서 $9.9971\times10^{-7}$로 경계가 조금 다르다. 여유를 두어 $N=640$을 쓰면 $7.65\times10^{-7}$이다.

\Needspace{54mm}

**문제 6 풀이.**

누적 제만 회전각은 다음과 같다.
$$
\theta_Z = \frac{E_Z T}{\hbar} = \frac{12.0 \times 1.2}{0.65821} \simeq 21.8775\,\mathrm{rad} \simeq 3.482\text{ 바퀴}.
$$
$2\pi$를 세 번 빼고 남은 각도는 $3.028\,\mathrm{rad}$ ($173.5^\circ$)여서 $\cos\theta_Z \simeq -0.99354$다. 따라서 보정 전 적도 네 축의 충실도는 $F_{xy} = (1 + \cos\theta_Z)/2 \simeq 0.00323$으로 거의 $0$이 되고, $z$축 두 상태($1.000$)와 평균하면 $(2\times 1.000 + 4\times 0.00323)/6 \simeq 0.33549$를 얻는다.

## 본문을 마치며 {#sec-epilogue}

7장부터 14장까지 이어진 여정의 핵심은 네 문장으로 요약된다.

1. 밸리 준위 간격 지도 $E_{\mathrm{VS}}(X) = 2|\Delta_{\mathrm{int}}(X)|$는 두 준위가 얼마나 떨어져 있는지만 알려 주며, 셔틀링 중 밸리 전이를 예측하려면 **복소 결합 위상 $\phi_v(X)$와 고유벡터의 시간 경로**를 함께 알아야 한다.
2. 스핀–밸리 공명에서는 두 간격이 같아지는 조건($E_Z \simeq E_{\mathrm{VS}}$)뿐 아니라 두 상태를 잇는 **미시적 투영 행렬원소 $M \neq 0$**이 함께 필요하며, 종방향 결합($\kappa$)과 횡방향 결합($M$)의 역할을 반드시 구별해야 한다.
3. 실험과 비교하려면 입력 상태와 판독 절차를 먼저 정한다. 밸리 사영과 스핀 반전은 점유율, 스핀 결맞음은 가로 성분, 6축 평균 충실도는 전달 채널, PSB 신호는 전하 판독이 반영하는 양이다. 앙상블 결맞음은 스핀 밀도행렬을 평균한 뒤 구한다.
4. 재현 가능한 수치 시뮬레이션과 물리적으로 정당화된 소자 모형은 별개의 성취다. **표준 bare-valley 기저 $\to$ 근거 있는 미시 투영 $\to$ 5단계 극한 검증 $\to$ 불확실성 및 소자 분석**이라는 순서를 지킬 때 비로소 실험과 견고하게 맞물리는 모델을 세울 수 있다.

여기까지 확립한 네 준위 순방향 계산을 바탕으로, [부록 A](../../appendices/A/appendixA.ko.md)에서는 설계 변수의 작은 변화가 관측량을 얼마나 바꾸는지 민감도 분석으로 확장한다.

\Needspace{83mm}

### 참고문헌

1. M. P. Losert et al., *PRX Quantum* **5**, 040322 (2024). 합금 무질서와 복소 밸리 결합 지형. [DOI](https://doi.org/10.1103/PRXQuantum.5.040322)
2. M. Volmer et al., *Nature Communications* **17**, 5448 (2026). 위치별 밸리 간격과 컨베이어 셔틀링의 스핀 결맞음. [DOI](https://doi.org/10.1038/s41467-026-74382-5)
3. Y. Oda, M. P. Losert, and J. P. Kestner, *Physical Review Letters* **136**, 020802 (2026). 밸리 여기 및 밸리 유도 스핀 위상 흐트러짐의 억제. [DOI](https://doi.org/10.1103/s624-dvvs)
4. A. Hosseinkhani and G. Burkard, *Physical Review B* **104**, 085309 (2021). 계면 단차, 밸리 간 쌍극자와 스핀–밸리 혼합. [DOI](https://doi.org/10.1103/PhysRevB.104.085309)
5. A. Hosseinkhani and G. Burkard, *Physical Review B* **106**, 075415 (2022). 자기장 기울기 유도 합성 SOC와 고유 SOC 간섭. [DOI](https://doi.org/10.1103/PhysRevB.106.075415)
6. SciPy 공식 문서. [solve_ivp와 DOP853](https://docs.scipy.org/doc/scipy/reference/generated/scipy.integrate.solve_ivp.html), [행렬 지수 expm](https://docs.scipy.org/doc/scipy/reference/generated/scipy.linalg.expm.html).
7. J. R. F. Lima and G. Burkard, *Physical Review B* **111**, 235439 (2025). 동일 에너지 간격과 다른 고유벡터 경로. [DOI](https://doi.org/10.1103/y4xf-zjjx)
8. P. Huang and X. Hu, *Physical Review B* **90**, 235315 (2014). 스핀–밸리 혼합과 실리콘 양자점의 스핀 이완 핫스폿. [DOI](https://doi.org/10.1103/PhysRevB.90.235315)
9. M. Künne et al., *Nature Communications* **15**, 4977 (2024). SpinBus 아키텍처와 밸리 의존 스핀 분열. [DOI](https://doi.org/10.1038/s41467-024-49182-4)
10. T. Salamone et al., *Physical Review B* **113**, 115304 (2026). 2-band $\mathbf k\cdot\mathbf p$ 모델과 밸리 간 쌍극자 행렬원소 계산. [DOI](https://doi.org/10.1103/vhwf-qbnc)
