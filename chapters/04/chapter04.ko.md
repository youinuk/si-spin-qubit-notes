---
title: "전자와 스핀을 옮기는 방법"
lang: ko-KR
footer: "실리콘 양자점과 스핀 큐비트 / 1부 4장"
---

# 4장. 전자와 스핀을 옮기는 방법

1–3장에서는 정지한 한두 개의 양자점 안에서 전자를 가두고, 스핀을 회전시키고, 위상과 얽힘을 읽는 법을 배웠다. 대규모 양자 프로세서로 확장하려면 멀리 떨어진 양자점 사이에 큐비트 정보를 실어 나르는 **스핀 셔틀링(spin shuttling)**이 필요하다. 이때 가장 먼저 세워야 할 원칙은 **“전자가 목적지에 도착했다”는 검사와 “스핀 중첩의 상대위상이 보존됐다”는 검사가 완전히 별개**라는 점이다.

이 장에서는 먼저 전자를 옮기는 두 가지 방식인 **점 사이 순차 이동(bucket-brigade)**과 **컨베이어 이동(conveyor-mode)**을 나란히 비교한다. 이어서 이동 중 전하·궤도·밸리가 바닥 상태를 유지하는 **전하 단열성**과, 위치마다 기울어지는 자기장 축을 스핀이 따라가는 **스핀 단열성 $\eta(t)$**를 정량적으로 유도한다. 마지막으로 위치에 따른 자기장의 방향이 고정되었을 때의 스칼라 위상 적분과, 축이 변할 때 필요한 **시간 순서(time-ordering)** 및 왕복 셔틀링의 동적·기하학적 위상, 비단열 회전, 그리고 반환점 $\pi$ 펄스 에코 조건을 정리한다. 스핀 기저와 부호 규약은 1–3장 및 [부록 B.1](../../appendices/B/appendixB.ko.md#sec-b-bases)과 같이 $(|\uparrow\rangle,|\downarrow\rangle)$, $|0\rangle=|\downarrow\rangle$, $|1\rangle=|\uparrow\rangle$, $H_Z=+(E_Z/2)\sigma_z$를 그대로 따른다.

## 4.1 두 가지 셔틀링 방식: 점 사이 순차 이동과 컨베이어 이동 {#sec-shuttling-modes}

### 점 사이 순차 이동(Bucket-brigade)

1장에서 살펴본 A–M–B 디튜닝 이동을 여러 양자점이 줄지어 선 배열 $D_1\to D_2\to D_3\to\cdots$에 차례로 이어 붙이는 방식이 **점 사이 순차 이동(bucket-brigade)**이다(그림 4.1(a)). [1] 예를 들어 $D_1$에서 $D_2$로 옮길 때는 $D_1$–$D_2$ 사이 배리어 장벽을 낮춰 터널 결합 $t_c$를 키우고, 두 플런저의 디튜닝 $\varepsilon_{12}$를 단열적으로 쓸어 전자를 넘긴 뒤 장벽을 닫는다. 이어 $D_2$–$D_3$ 구간에서 같은 과정을 반복한다.

- **제어 부담:** 점이 $N$개라면 인접한 $N-1$개 전이 구간마다 교차 정전 결합, 디튜닝, 배리어 결합 $t_c$, 스윕 속도를 모두 개별적으로 보정해야 한다.
- **회피 교차와 누설 위험:** 어느 한 쌍에서라도 $t_c$가 너무 작거나 국소 밸리 간격 $E_{\mathrm{VS}}$가 좁으면, 피할 수 없는 작은 회피 교차를 지나며 들뜬 전하·밸리 상태로 튀어 나가는 비단열 누설이 생긴다.
- **이산적 위상 누적:** 각 양자점마다 라모어 주파수 $f_L$와 체류 시간이 다르므로 단계마다 누적 위상을 추적해 보정해야 한다.

### 컨베이어 이동(Conveyor-mode)과 4상 사인파

점마다 정지 우물을 하나씩 건너뛰는 대신, **전자를 담은 퍼텐셜 우물 최솟점 자체를 칩 위에서 연속적으로 미끄러뜨리는 방식**이 **컨베이어 이동(conveyor-mode)**이다(그림 4.1(b)). [2, 3] 채널 위에 게이트 $G_1, G_2, G_3, G_4, G_5, G_6,\dots$가 나란히 놓여 있을 때, 4개 간격으로 묶어($G_1\cdot G_5$, $G_2\cdot G_6$, $G_3\cdot G_7$, $G_4\cdot G_8$) 단 4개의 제어선에만 $90^\circ$($\pi/2$)씩 위상차를 둔 사인파 전압을 건다(4상 클라비에 게이트, 4-phase clavier gates).

$$
V_m(t) = V_0\cos\!\left(\omega_d t - (m-1)\frac{\pi}{2}\right),
\qquad m=1,2,3,4.
$$

전자는 양($+$)의 전압이 가장 높은 게이트 아래(퍼텐셜 최솟점)에 모인다. 그림 4.1(b)의 맨 위 스냅샷($\omega_d t=0$)처럼 $G_1$과 $G_5$ 아래에 우물이 생기지만, 그 한가운데($G_3$ 아래)에는 가장 높은 전위 장벽이 가로막고 있다. 따라서 $G_1$ 아래 우물에 실려 있던 전자는 그림 4.1(b)의 다섯 스냅샷($\omega_d t = 0, \pi/2, \pi, 3\pi/2, 2\pi$)을 따라 자신이 타고 있는 **바로 그 우물**과 함께 $G_1\to G_2\to G_3\to G_4\to G_5$로 매끄럽게 1파장 $\lambda$ 전진한다. 표면 게이트에서 수십 $\mathrm{nm}$ 아래에 묻힌 Si 양자우물 깊이에서는 이산 게이트의 고차 공간 성분이 정전적으로 부드럽게 걸러져, 교육용 연속 진행파 퍼텐셜 모형으로 기술된다.

$$
V(x,t) = -V_0\cos(kx - \omega_d t),
\qquad
k = \frac{2\pi}{\lambda},
\qquad
x_{\min}(t) = \frac{\omega_d}{k}\,t = f_d\lambda\,t .
$$

왕복 셔틀링은 파형 위상 $\omega_d t$의 진행 방향을 되돌려 우물 최솟점을 거꾸로 미끄러뜨리는 제어다. 여기서 공간 파장 $\lambda = 2\pi/k$는 게이트 4개 폭에 해당하는 **반복 주기**(보통 $200\text{--}300\,\mathrm{nm}$)이지, 셔틀링 거리 $L$ 자체가 아니다. 실제 이동 거리 $L$은 파형을 몇 주기 돌리느냐에 따라 $\lambda$보다 짧을 수도(예: $0\text{--}160\,\mathrm{nm}$), 여러 배 길 수도(예: 수 $\mu\mathrm m$) 있다. 장거리 수송 소자(QuBus)에서는 정적 양자점 배열 옆에 전용 컨베이어 게이트 열을 깔기도 하고, 소형 선형 배열에서는 기존 플런저·배리어 게이트에 위상차 파형을 직접 걸어 구동하기도 한다. [2, 4]

![**그림 4.1.** 두 가지 스핀 셔틀링 방식의 퍼텐셜 비교. (a) 점 사이 순차 이동(bucket-brigade): 인접한 정적 양자점 $D_1\to D_2\to D_3$ 사이의 배리어와 디튜닝을 단계별로 조절해 전자를 넘긴다. (b) 컨베이어 이동(conveyor-mode): 4개 주기로 묶은 게이트에 $90^\circ$ 위상차 사인파를 걸어 진행파 퍼텐셜 $V(x,t)=-V_0\cos(kx-\omega_d t)$를 만든다. 전자는 자신이 탄 우물 하나를 따라 다섯 스냅샷($0\to 2\pi$)에 걸쳐 $x(t)=f_d\lambda t$로 연속 이동한다.](figures/shuttling-modes.png){#fig-shuttling-modes}

**예제 4.1. 컨베이어 파형 주파수 $\omega_d$는 라모어 주파수 $\omega_L$과 같아야 하는가?** 공간 파장이 $\lambda = 200\,\mathrm{nm}$인 컨베이어에 파형 주파수 $f_d = \omega_d/(2\pi) = 10\,\mathrm{MHz}$를 걸자. 우물의 이동 속도는
$$
v = f_d\lambda = (10\times 10^{-3}\,\mathrm{ns}^{-1})(200\,\mathrm{nm}) = 2.0\,\mathrm{nm/ns}\;(2.0\,\mathrm{m/s})
$$
이며, 거리 $L=160\,\mathrm{nm}$($0.80\lambda$)를 이동하는 데 $T = L/v = 80\,\mathrm{ns}$가 걸린다. 이때 스핀의 라모어 주파수가 $f_L = 50\,\mathrm{MHz}$처럼 $f_d$와 전혀 달라도 전하 운반은 정상적으로 이루어진다. $\omega_d$는 **우물을 미는 전기 파형의 주파수**일 뿐 스핀 공명 조건이 아니다. (5장에서 다룰 컨베이어 EDSR처럼 이동 자체로 스핀을 공명 회전시킬 때에만 왕복 진동 주파수를 경로 평균 $f_L$에 맞춘다.)

### 왜 사인파를 쓰며, 파형 왜곡·정전 무질서·전하 잡음은 어떻게 다른가

- **사인파 대 구형파(그림 4.2):** $10\,\mathrm{MHz}$ 사인파는 기본 주파수 $f_d$ 하나뿐이지만, 같은 주파수의 구형파는 직각 모서리를 만들기 위해 $3f_d, 5f_d, 7f_d,\dots$의 강한 홀수 고조파를 포함한다. 희석 냉동기 안의 동축 케이블과 저역통과 필터는 고주파를 강하게 감쇠시키므로 구형파는 배선 대역폭 부담이 크다. 또한 이웃 게이트 간 정전 용량 결합 전류는 $I = C\,dV/dt$로 고주파 성분일수록 커지므로, 사인파를 써야 **고주파 크로스토크**와 급격한 우물 변형에 의한 궤도 여기를 줄일 수 있다.
- **결정론적 파형 왜곡:** 4개 제어선 간의 감쇠 불균형, $90^\circ$에서 벗어난 위상 오차(예: 케이블 길이 차로 $95^\circ$), 필터·개방 게이트 끝단의 임피던스 불일치에 의한 **신호 반사**는 하드웨어에 고정된 **결정론적 왜곡**이다. 시행마다 무작위로 변하지는 않지만, 우물 깊이와 이동 속도를 매 시행 똑같은 패턴으로 출렁이게 만든다.
- **정전 무질서(static electrostatic disorder) 대 전하 잡음(charge noise):** 계면에 영구히 박힌 고정 전하 결함, SiGe 합금 불균일, 게이트 식각 오차는 채널 바닥에 시간에 대해 고정된 울퉁불퉁한 **정전 무질서 웅덩이**를 만든다. 움직이는 우물이 너무 얕거나 속도가 빠르면 전자가 이 고정 웅덩이에 걸려 뒤처질 수 있다. 반면 **전하 잡음**은 결함 상태가 시간에 따라 확률적으로 바뀌며($1/f$ 잡음) 시행마다 퍼텐셜을 다르게 흔드는 무작위 잡음이다.
- **위치별 제만·밸리 변화:** 전자가 채널을 따라 이동하면 미세자석 때문에 $f_L(x)$와 자기장 축 $\hat{\mathbf n}(x)$이 변해 스핀 위상·회전에 직접 작용하고, 동시에 계면 원자층 계단과 합금 무질서 때문에 밸리 간격 $E_{\mathrm{VS}}(x)$와 밸리 위상 $\phi_v(x)$도 변해 밸리 누설 위험이 생긴다(7–12장).

![**그림 4.2.** 4상 사인파 파형과 주파수 성분 비교. (a) $f_d=10\,\mathrm{MHz}$(주기 $100\,\mathrm{ns}$)일 때 4개 제어선에 인가하는 $90^\circ$ 위상차 사인파. (b) 사인파(기본파 $1f_d$만 존재)와 구형파(홀수 고조파 $3f_d,5f_d,\dots$ 포함)의 푸리에 진폭. 구형파의 고주파 성분은 냉동기 필터 감쇠와 게이트 간 정전 크로스토크를 키운다.](figures/conveyor-waveform.png){#fig-conveyor-waveform}

| 비교 항목 | 점 사이 순차 이동 (Bucket-brigade) | 컨베이어 이동 (Conveyor-mode) |
|:---|:---|:---|
| **제어 방식** | 인접 정적 양자점의 디튜닝·배리어를 한 칸씩 순차 조절 | 4상 위상차 사인파로 진행파 우물 최솟점을 연속 이동 |
| **배선·보정 부담** | 점 수에 비례해 모든 점 쌍의 $\varepsilon, t_c$ 개별 보정 필요 | 4개 위상선 공유로 장거리 확장에 유리 |
| **주요 물리 위험** | 피할 수 없는 작은 회피 교차, 단계별 튜닝·위상 추적 | 우물 깊이·속도 한계, 결정론적 파형 왜곡, 정전 무질서 웅덩이 |
| **위치별 스핀·밸리** | 점별 $f_L$ 차이와 계면 $E_{\mathrm{VS}}$ 변화에 따른 단계별 누설 | 연속 이동 중 $\hat{\mathbf n}(x), f_L(x), E_{\mathrm{VS}}(x), \phi_v(x)$ 변동과 $1/f$ 전하 잡음 |

## 4.2 두 가지 단열성: 전하·궤도 단열성과 스핀 단열성 $\eta(t)$ {#sec-adiabaticity}

이동 중 전자의 **공간·밸리 자유도**와 **스핀 자유도**는 에너지 간격과 변화율이 전혀 다르므로 두 단열 조건을 분리해 평가해야 한다.

- **전하 단열성(charge adiabaticity):** 전자가 움직이는 우물의 바닥 궤도($\Delta E_{\mathrm{orb}}$)와 바닥 밸리($E_{\mathrm{VS}}$) 상태를 이탈하지 않고 따라가는 조건.
- **스핀 단열성(spin adiabaticity):** 위치마다 방향이 기울어지는 국소 자기장 축 $\hat{\mathbf n}(t)$의 변화를 스핀이 따라가는 조건.

### 해밀토니안에서 출발하는 스핀 단열 지표 $\eta(t)$ 유도

시각 $t$에서 전자가 느끼는 총 유효 자기장(외부장 $+$ 미세자석 장)의 크기와 방향을 라모어 각주파수 $\omega_L(t)=2\pi f_L(t)$와 3차원 단위벡터 $\hat{\mathbf n}(t)=(\sin\theta\cos\phi,\,\sin\theta\sin\phi,\,\cos\theta)$로 쓰자. 실험실의 시간에 무관한 고정 $z$축 기저 $(|\uparrow\rangle,|\downarrow\rangle)$에서 스핀 해밀토니안은 다음과 같다.

$$
H(t) = \frac{\hbar\omega_L(t)}{2}\bigl(\hat{\mathbf n}(t)\cdot\boldsymbol\sigma\bigr)
= \frac{\hbar\omega_L(t)}{2}
\begin{pmatrix}
\cos\theta(t) & e^{-i\phi(t)}\sin\theta(t) \\
e^{+i\phi(t)}\sin\theta(t) & -\cos\theta(t)
\end{pmatrix}.
$$

각 시각 $t$에서 이 행렬을 대각화한 순간 고유상태 $|+(t)\rangle$(고윳값 $+\frac{\hbar\omega_L}{2}$)와 $|-(t)\rangle$(고윳값 $-\frac{\hbar\omega_L}{2}$)를 고정 기저의 중첩으로 쓰자.

$$
|+(t)\rangle = \cos\frac{\theta(t)}{2}|\uparrow\rangle + e^{i\phi(t)}\sin\frac{\theta(t)}{2}|\downarrow\rangle,\qquad
|-(t)\rangle = -\sin\frac{\theta(t)}{2}|\uparrow\rangle + e^{i\phi(t)}\cos\frac{\theta(t)}{2}|\downarrow\rangle.
$$

두 순간 고유벡터를 열로 묶어 유니터리 변환 행렬 $U(t)=\bigl(|+(t)\rangle,\,|-(t)\rangle\bigr)$를 만들고, 상태벡터 $|\psi(t)\rangle = U(t)\mathbf c(t)$를 슈뢰딩거 방정식 $i\hbar\partial_t|\psi\rangle = H(t)|\psi\rangle$에 대입하면 2.3절의 회전 좌표계 변환 및 9.4절의 이동 밸리 기저 변환과 완전히 같은 형식의 유효 해밀토니안을 얻는다. 이때 $U^\dagger$의 행이 브라 $\langle m(t)|$이고 $\dot U$의 열이 $|\partial_t n(t)\rangle$이므로 행렬 곱 $(U^\dagger\dot U)_{mn}$은 곧바로 내적 $\langle m(t)|\partial_t n(t)\rangle$가 된다.

$$
i\hbar\dot{\mathbf c}(t) = H_{\mathrm{inst}}(t)\mathbf c(t),
\qquad
H_{\mathrm{inst}}(t) = U^\dagger HU - i\hbar U^\dagger\dot U
= \begin{pmatrix}
+\frac{\hbar\omega_L}{2} - i\hbar\langle +|\partial_t +\rangle & -i\hbar\langle +|\partial_t -\rangle \\
-i\hbar\langle -|\partial_t +\rangle & -\frac{\hbar\omega_L}{2} - i\hbar\langle -|\partial_t -\rangle
\end{pmatrix}.
$$

고정 기저 $|\uparrow\rangle,|\downarrow\rangle$는 상수이므로 시간 미분 $\partial_t$는 앞의 계수에만 걸린다. $|\partial_t +(t)\rangle = -\frac{\dot\theta}{2}\sin\frac{\theta}{2}|\uparrow\rangle + \bigl(\frac{\dot\theta}{2}\cos\frac{\theta}{2}+i\dot\phi\sin\frac{\theta}{2}\bigr)e^{i\phi}|\downarrow\rangle$에 브라 $\langle -(t)|$를 내적하면 위상 $e^{-i\phi}e^{+i\phi}=1$이 상쇄되며 다음을 얻는다.

$$
\langle -(t)\mid\partial_t +(t)\rangle
= \frac{\dot\theta}{2}\!\left(\sin^2\frac{\theta}{2}+\cos^2\frac{\theta}{2}\right)
+ i\dot\phi\sin\frac{\theta}{2}\cos\frac{\theta}{2}
= \frac{\dot\theta}{2} + i\frac{\dot\phi}{2}\sin\theta .
$$

구면좌표계에서 단위벡터의 시간 미분은 직교 단위벡터 $\hat{\boldsymbol\theta}, \hat{\boldsymbol\phi}$ 방향으로 $\dot{\hat{\mathbf n}} = \dot\theta\,\hat{\boldsymbol\theta} + (\dot\phi\sin\theta)\,\hat{\boldsymbol\phi}$이므로, 위 내적의 절댓값을 취하면 축 회전 속력 $\lvert\dot{\hat{\mathbf n}}(t)\rvert = \sqrt{\dot\theta^2 + \sin^2\theta\,\dot\phi^2}$의 절반이 정확히 나타난다. 두 순간 고유상태를 섞는 비대각 결합 크기 $\lvert V_{-+}\rvert = \hbar\lvert\langle -|\partial_t +\rangle\rvert$를 대각 에너지 간격 $\Delta E(t)=\hbar\omega_L(t)$로 나누면 **스핀 국소 단열 지표 $\eta(t)$**가 완성된다.

$$
\eta(t)
= \frac{\lvert\langle -(t)\mid\partial_t +(t)\rangle\rvert}{\omega_L(t)}
= \frac{\lvert\dot{\hat{\mathbf n}}(t)\rvert}{2\omega_L(t)}.
$$

같은 공간 경로를 지날 때 $\dot{\hat{\mathbf n}} = \dot x\,\partial_x\hat{\mathbf n}$이므로, 이동 속도 $v=\lvert\dot x\rvert$가 빠를수록 분자가 커지고 외부장과 미세자석 장이 상쇄되어 $\lvert\mathbf B\rvert$($\omega_L$)가 작아지는 구간에서는 분모가 작아져 $\eta(t)$가 급격히 커진다.

**2부(9장) 밸리 동역학과의 1:1 대응.** 위 3차원 스핀 공식에서 적도면 제약($\theta=\pi/2, \dot\theta=0, \sin\theta=1$)과 $\phi\to -\phi_v(t)$, $\omega_L\to\omega_v=E_{\mathrm{VS}}/\hbar$를 대입하면, 9.3–9.4절에서 유도하는 밸리 비대각 결합 $\lvert\langle e|\partial_t g\rangle\rvert = \lvert\dot\phi_v\rvert/2$와 밸리 단열 지표 $\eta_v(t) = \lvert\dot\phi_v\rvert/(2\omega_v)$가 특수 경우로 그대로 떨어진다. 1부의 스핀 축 고정·변동과 2부의 밸리 위상 고정·변동은 수학적으로 동일한 2준위 기저 변환 구조다.

### 전하는 단열인데 스핀만 의도적으로 비단열이 되는 조건

**예제 4.2. 전하는 우물에 머물지만 스핀은 새 축 주위로 세차를 시작하는 속도.** 거리 $10\,\mathrm{nm}$ 구간을 지나며 국소 자기장 축이 $0^\circ$에서 $45^\circ$($\pi/4\simeq 0.785\,\mathrm{rad}$)로 기울어지고, 그 구간의 라모어 주파수가 $f_L=35\,\mathrm{MHz}$($\omega_L=2\pi f_L\simeq 0.220\,\mathrm{rad/ns}$, $E_Z\simeq 0.145\,\mu\mathrm{eV}$), 밸리 간격은 $E_{\mathrm{VS}}=100\,\mu\mathrm{eV}$($\omega_v=E_{\mathrm{VS}}/\hbar\simeq 152\,\mathrm{rad/ns}$)라 하자(그림 4.3). 전자를 속도 $v=5.0\,\mathrm{nm/ns}$로 밀어 $2.0\,\mathrm{ns}$ 만에 통과시킨다.
- **스핀 판정:** 축 회전 속력은 $\lvert\dot{\hat{\mathbf n}}\rvert \simeq 0.785/2.0 \simeq 0.393\,\mathrm{rad/ns}$이므로 $\eta = 0.393/(2\times 0.220) \simeq 0.89$로 $1$에 가깝다. 수치 시뮬레이션(그림 4.3(b))에서 $v=0.2\,\mathrm{nm/ns}$($\eta=0.036$)일 때는 비단열 여기 확률이 $P_+=0.25\%$로 스핀이 새 축을 따라가지만, $v=5.0\,\mathrm{nm/ns}$에서는 $P_+=14.4\%$로 순간 급변 극한 $\sin^2(\pi/8)=14.6\%$에 거의 도달한다.
- **전하·밸리 판정:** 같은 $2.0\,\mathrm{ns}$ 동안 밸리 각주파수 $\omega_v\simeq 152\,\mathrm{rad/ns}$는 스핀의 $\omega_L$보다 약 $690$배 크다. 궤도 간격 $\Delta E_{\mathrm{orb}}\sim 1\,\mathrm{meV}$는 그보다 $10$배 더 크다. 따라서 전자는 들뜬 궤도·밸리로 누설되지 않고 바닥 우물에 안전하게 머문다(**전하 단열**).

**왜 정지해 있던 바닥 스핀이 갑자기 세차 운동을 시작하는가?** 2.3절과 같이 $H_Z = +\frac{\hbar}{2}\boldsymbol\omega_L\cdot\boldsymbol\sigma$($\boldsymbol\omega_L = \frac{g\mu_B}{\hbar}\mathbf B$, $g>0$)를 따르는 실리콘 전자 스핀의 블로흐 벡터 $\mathbf r$은 실험실 좌표계에서 $\dot{\mathbf r} = \boldsymbol\omega_L\times\mathbf r$로 운동한다(고전 토크 꼴 $\dot{\mathbf S} = \gamma\,\mathbf S\times\mathbf B$로 적을 때는 전자의 음의 자기회전비 $\gamma=-g\mu_B/\hbar<0$가 들어가 같은 방향을 준다). 출발점($x=0$)에서 바닥 상태 $|\downarrow\rangle$의 블로흐 벡터 $\mathbf r=(0,0,-1)$은 $\boldsymbol\omega_L(0)$와 반평행하므로 외적 $\boldsymbol\omega_L(0)\times\mathbf r=\mathbf 0$, 즉 실험실에서도 정지해 있다. 그런데 $v=5.0\,\mathrm{nm/ns}$로 빠르게 이동해 도착하면 스핀은 여전히 원래 $-z$ 방향을 향하고 있는 반면, 도착점의 자기장 축은 $xz$ 평면에서 $45^\circ$ 기울어져 있다. 이제 두 벡터 사이에 $45^\circ$ 각도가 벌어져 $\boldsymbol\omega_L\times\mathbf r\neq\mathbf 0$이 되므로, 도착 순간부터 스핀은 기울어진 새 축 주위를 $f_L$ 주파수로 원뿔 세차하기 시작한다. 이상적 급변 극한에서 정확히 반 주기($180^\circ$) 기다리면 남극 $(0,0,-1)$에 있던 스핀이 $45^\circ$ 축에 대칭 이동해 적도면 $(-1,0,0)$에 도달하며, 이것이 5장에서 배울 **비단열 컨베이어 게이트**의 출발점이다.

![**그림 4.3.** 전하 단열성과 스핀 비단열성의 분리(예제 4.2 수치 시뮬레이션). (a) $10\,\mathrm{nm}$ 동안 자기장 축이 $0^\circ\to 45^\circ$ 기울어지는 구간($f_L=35\,\mathrm{MHz}$, $E_{\mathrm{VS}}=100\,\mu\mathrm{eV}$). (b) 시간 의존 슈뢰딩거 방정식으로 계산한 도착 시점 스핀 비단열 확률 $P_+$ 대 이동 속도 $v$. $v=0.2\,\mathrm{nm/ns}$에서는 스핀이 새 축을 따라가지만, $v=5.0\,\mathrm{nm/ns}$에서는 전하는 단열이면서 스핀은 급변 극한($14.6\%$)에 도달해 기울어진 축 주위로 세차를 시작한다.](figures/adiabatic-regimes.png){#fig-adiabatic-regimes}

### 왜 $\eta(t)\ll 1$ 하나만으로 최종 오차가 보장되지 않는가

$\eta(t)\ll 1$은 단열 근사를 점검하는 **국소 지표**일 뿐, 최종 셔틀링 오차의 보증서가 아니다. [5] 다음 네 가지 요인을 반드시 함께 확인해야 한다.

| 확인 항목 | $\eta(t)\ll 1$만으로 부족한 이유 | 구체적 실례 |
|:---|:---|:---|
| **다른 에너지 간격** | 스핀 $\eta$에는 $E_Z$만 들어가 다른 자유도의 교차를 보지 못함 | 스핀 $\eta=0.01$이어도 경로 도중 $E_{\mathrm{VS}}\approx E_Z$인 스핀–밸리 핫스폿(11–12장)이나 낮은 $E_{\mathrm{VS}}$ 포켓을 지나면 누설 발생 |
| **전체 경로의 간섭** | 국소값 $\eta(t)$는 경로 전 구간의 보강·상쇄 간섭을 모름 | 그림 4.4(b)처럼 동일한 유한 $\eta=0.22$ 연속 기울기 두 구간이라도 중간 동적 위상 $\phi_{\mathrm{mid}}$에 따라 최종 오차가 $4$배로 보강되거나 $0$으로 상쇄됨(9장 표와 동일 원리) |
| **주기적 공명 구동과 가속 엣지** | 매 순간 $\eta\ll 1$이어도 주기 진동이 $f_L$과 공명하면 오차가 누적됨 | 그림 4.4(a): 작은 각도 진동 $\theta_0=0.10\,\mathrm{rad}$는 항상 $\eta_{\max}=0.05\ll 1$이지만, $f_{\mathrm{drive}}=f_L=50\,\mathrm{MHz}$에서 $200\,\mathrm{ns}$ 만에 $P_\uparrow\approx 100\%$로 뒤집힘(5장 컨베이어 EDSR의 원리). 출발·정지 시 급가속 엣지도 고주파 전이를 유발 |
| **초기 준비 상태** | $\eta\ll 1$은 고유상태 점유율 유지 여부만 주로 가늠함 | 큐비트가 중첩 상태 $(\lvert\uparrow\rangle+\lvert\downarrow\rangle)/\sqrt 2$라면 점유율 누설이 $0\%$여도 동적 위상 보정 오차나 저주파 잡음으로 충실도가 급락 |

![**그림 4.4.** 국소 지표 $\eta(t)\ll 1$의 두 가지 한계(정확한 시간 전진 시뮬레이션). (a) $\theta(t)=0.10\cos(2\pi f_{\mathrm{drive}}t)$로 축이 미세하게 왕복할 때 전 구간에서 $\eta_{\max}=0.05\ll 1$이지만, 공명($f_{\mathrm{drive}}=f_L=50\,\mathrm{MHz}$)에서는 $t=200\,\mathrm{ns}$에 스핀이 완전히 뒤집힌다(비공명 $35\,\mathrm{MHz}$는 $4\%$ 미만 유지). (b) 동일한 유한 $\eta=0.22$ 연속 선형 기울기($0^\circ\to 15^\circ$, $15^\circ\to 30^\circ$) 두 구간 사이의 동적 위상 $\phi_{\mathrm{mid}}$에 따른 보강($6.51\%$, 단일 구간의 약 $4$배)·상쇄($0\%$) 간섭.](figures/eta-limitations.png){#fig-eta-limits}

## 4.3 고정 축 위상 적분 대 변하는 축(시간 순서) {#sec-time-ordering}

이동 중 자기장의 **크기**가 변하는 것과 **방향**이 변하는 것은 수학적 구조가 완전히 다르다(그림 4.5(a)).

- **고정 축(fixed axis):** 전자가 이동하며 자기장 크기 $\lvert\mathbf B(x)\rvert$($=h f_L(x)/(g\mu_B)$)는 변할 수 있지만, 방향 단위벡터 $\hat{\mathbf n}(x)=\hat{\mathbf z}$가 전 구간에서 일정한 경우다(예: 강한 $z$축 외부장 $+$ 종방향 기울기만 존재).
- **변동 축(varying axis):** 위치 $x(t)$에 따라 총 자기장의 방향 $\hat{\mathbf n}[x(t)]$ 자체가 기울어져 변하는 경우다(예: $0\,\mathrm{nm}$에서 $z$축, $40\,\mathrm{nm}$에서 $45^\circ$ 기울어짐).

### 교환자 $[H(t), H(t')]$의 벡터곱 증명

단일 스핀의 파울리 행렬 곱셈 항등식 $(\mathbf a\cdot\boldsymbol\sigma)(\mathbf b\cdot\boldsymbol\sigma) = (\mathbf a\cdot\mathbf b)I + i(\mathbf a\times\mathbf b)\cdot\boldsymbol\sigma$에서 순서를 바꾼 식을 빼면 대칭인 내적 $\mathbf a\cdot\mathbf b$가 사라지고 외적만 남는다. 따라서 서로 다른 두 시각 $t, t'$의 스핀 해밀토니안 교환자는 다음과 같다.

$$
\bigl[H(t),\, H(t')\bigr]
= \frac{\hbar^2\omega_L(t)\omega_L(t')}{4}
  \bigl[\hat{\mathbf n}(t)\cdot\boldsymbol\sigma,\,\hat{\mathbf n}(t')\cdot\boldsymbol\sigma\bigr]
= i\,\frac{\hbar^2\omega_L(t)\omega_L(t')}{2}\,
  \bigl(\hat{\mathbf n}(t)\times\hat{\mathbf n}(t')\bigr)\cdot\boldsymbol\sigma .
$$

1. **고정 축에서 스칼라 위상 적분이 성립하는 조건:** 모든 시각에 대해 $\hat{\mathbf n}(t)\times\hat{\mathbf n}(t')=\mathbf 0$이면 $[H(t),H(t')]=0$으로 가환한다. 이때만 시간 순서를 신경 쓰지 않고 단순 스칼라 적분으로 전체 시간 전진 연산자를 닫힌 식으로 쓸 수 있다.
$$
U_{\mathrm{fixed}} = \exp\!\left(-i\frac{\theta}{2}\sigma_z\right),
\qquad
\theta = 2\pi\int_0^T f_L[x(t)]\,dt .
$$
   만약 공통 출발점 $x_0$에서 끝점 $x_1$까지 대기 없이 등속 $v$로 왕복하면 $dt=\lvert dx\rvert/v$이고 갈 때와 올 때가 더해져 $\theta_{\mathrm{round}} = \frac{4\pi}{v}\int_{x_0}^{x_1} f_L(s)\,ds$가 된다(6장의 합성 위상 보정 모형 출발식이다).
2. **변동 축에서는 시간 순서(time-ordering)가 필수:** $\hat{\mathbf n}(t)\times\hat{\mathbf n}(t')\neq\mathbf 0$이면 서로 다른 시각의 해밀토니안이 가환하지 않으므로, 짧은 시간 구간 $\Delta t_k$마다 회전 행렬을 시간 순서대로 곱하는 시간 순서 지수 연산자 $U = \mathcal T\exp\!\bigl(-\frac{i}{\hbar}\int H(t)\,dt\bigr) \simeq \prod_k U_k$를 써야 한다.

**예제 4.3. 대칭 왕복 반례 — 스칼라 $f_L(x)$ 지도만으로 스핀 진화를 결정할 수 없는 이유.** 공개 데이터처럼 각 위치의 주파수 크기 $f_L(x)$만 알고 방향 $\hat{\mathbf n}(x)$ 변화를 모른 채 스칼라 적분 모형을 적용하면 어떤 오류가 생기는지 확인하는 반례다. 편도 구간이 $z$축 $\pi/4$ 회전 뒤 $x$축 $\pi/4$ 회전($U_{\mathrm{out}} = R_x(\pi/4)R_z(\pi/4)$)이고, 복귀 구간이 역순으로 같은 두 구간을 되짚는 대칭 왕복($U_{\mathrm{back}} = R_z(\pi/4)R_x(\pi/4)$)을 생각하자. 바닥 상태 $|0\rangle=|\downarrow\rangle$(블로흐 남극 $(0,0,-1)$)에 실제 시간 순서 연산자 $U_{\mathrm{round}} = U_{\mathrm{back}}U_{\mathrm{out}} = R_z(\pi/4)R_x(\pi/2)R_z(\pi/4)$를 차례로 적용하면(그림 4.5(b)):
- 첫 $R_z(\pi/4)$: 남극 $(0,0,-1)$ 유지.
- 가운데 $R_x(\pi/2)$: $+x$축 오른손 $90^\circ$ 회전으로 $+y$축 $(0,+1,0)$으로 이동.
- 마지막 $R_z(\pi/4)$: 적도면 위에서 $+45^\circ$ 더 돌아 $(-1/\sqrt 2, +1/\sqrt 2, 0)$에 도착 $\implies P_\uparrow = \frac{1}{2}$ ($50\%$).

반면 축 방향 $\hat{\mathbf n}(x)$을 모른 채 크기 적분($\pi/4\times 4 = \pi$)만 합친 스칼라 모형 $R_z(\pi)|\downarrow\rangle$은 남극에 머문다며 $P_\uparrow = 0$이라는 정반대 예측을 내놓는다. 6장에서 다룰 이동 기반 게이트 실험의 공개 라모어 주파수 표 $f_L(x)$ 역시 자기장 **크기** 정보일 뿐 각 위치의 **방향 $\hat{\mathbf n}(x)$**과 파형 왜곡이 포함된 **실제 이동 궤적 $x(t)$**를 담고 있지 않으므로, 스칼라 위상 모형을 실제 소자에 적용하려면 벡터 유효장과 왕복 Ramsey 실측 비교가 별도로 필요하다.

![**그림 4.5.** 고정 축과 변동 축의 차이 및 시간 순서 반례. (a) 동일한 라모어 주파수 프로파일 $f_L(x)$라도 방향 $\theta(x)$가 고정된 경우($[H(t),H(t')]=0$)와 중간에서 $45^\circ$ 기울어지는 경우($\hat{\mathbf n}(t)\times\hat{\mathbf n}(t')\neq\mathbf 0$)의 동역학은 다르다. (b) 대칭 왕복 $R_z(\pi/4)R_x(\pi/2)R_z(\pi/4)|\downarrow\rangle$의 실제 블로흐 궤적(적도 도착, $P_\uparrow=0.5$)과 스칼라 적분 예측 $R_z(\pi)|\downarrow\rangle$(남극 정지, $P_\uparrow=0$)의 대조.](figures/fixed-vs-varying-axis.png){#fig-fixed-varying}

## 4.4 왕복 셔틀링의 세 효과와 반환점 $\pi$ 펄스 에코 {#sec-roundtrip}

전자를 $x_0\to x_1\to x_0$로 왕복시킬 때 스핀 상태에 남는 물리 효과는 **동적 위상**, **기하학적(베리) 위상**, **비단열 회전** 세 가지로 갈라 보아야 한다.

### 왕복 시 동적 위상 · 기하학적(베리) 위상 · 비단열 회전

1. **동적 위상(dynamic phase) — 왕복 모두 더해짐:** 복귀 시 위치 $x$는 거꾸로 움직이지만 시간 $dt>0$는 앞으로 흐르고 $f_L(x)>0$도 양수다. 따라서 편도 위상 $+\theta_0$와 복귀 위상 $+\theta_0$가 더해져 총 $2\theta_0$가 누적된다(축이 고정되든 변하든 셔틀링 중 항상 쌓인다).
2. **기하학적(베리) 위상(geometric / Berry phase) — 단위구 폐곡선 입체각 $\Omega$:** 단열 극한($\eta\to 0$)에서 4.2절의 비대각 항을 생략하면 대각 방정식 $i\hbar\dot c_+ = (E_+ - i\hbar\langle +|\partial_t +\rangle)c_+$가 남고, 양변을 $i\hbar$로 나누어 적분하면 $c_+(2T) = \exp\!\bigl(-\frac{i}{\hbar}\int_0^{2T} E_+\,dt + i\gamma_+\bigr)c_+(0)$을 얻는다. 여기서 두 번째 위상 $\gamma_+$에 연쇄 법칙 $dt\,\partial_t = d\hat{\mathbf n}\cdot\nabla_{\hat{\mathbf n}}$을 적용하면 시간 $t$가 사라지고 단위구 위 곡선 $C$의 선적분만 남는다. [6]
$$
\gamma_+ = i\int_0^{2T}\langle +(t)\mid\partial_t +(t)\rangle\,dt
= i\oint_C \langle +(\hat{\mathbf n})\mid\nabla_{\hat{\mathbf n}} +(\hat{\mathbf n})\rangle\cdot d\hat{\mathbf n}
= -\frac{\Omega}{2}.
$$
   여기서 단위구 위의 곡선 $C$는 전자의 2차원 칩 실공간 경로 자체가 아니라, 각 위치에서 전자가 느끼는 **자기장 방향 화살표 $\hat{\mathbf n}(t)$의 끝점을 반지름 $1$인 구에 찍어 이은 궤적**이다. 단일 게이지(예: 4.2절의 $|-(t)\rangle$)는 북극이나 남극에 좌표 특이점을 갖지만, 게이지 불변인 스토크스 정리(폐곡선 내부 곡률 면적분)로 계산하면 스핀 $1/2$의 두 순간 고유상태가 둘러싼 **입체각 $\Omega$**에 비례하는 $\gamma_\pm = \mp\Omega/2$(상대 기하학적 위상 $\Delta\gamma = \gamma_- - \gamma_+ = \Omega$)를 얻는다.
   - **1차원 동일 경로 단열 왕복($x_0\to x_1\to x_0$):** 단위구 위에서 $\hat{\mathbf n}(x)$가 한 선분을 내려갔다가 정확히 같은 선분을 거꾸로 되짚어 올라오므로 둘러싼 면적 $\Omega=0$이 되어 기하학적 위상이 **상쇄**된다(그림 4.6(a) 주황색 선). 이상적 단열 극한($\eta\to 0$)에서는 동적 위상 $2\theta_0$만 남는다.
   - **2차원 루프 단열 이동:** 2차원 양자점 배열을 한 바퀴 돌거나 갈 때와 올 때 다른 경로를 써서 단위구 위에 닫힌 고리를 만들면 $\Omega\neq 0$이 되어 동적 위상에 추가로 기하학적 위상이 남는다(그림 4.6(a) 청록색 구면 8분원 $\Omega=\pi/2$).
3. **비단열 회전(diabatic rotation) — 왕복해도 자동 상쇄되지 않음:** 유한 속도($\eta>0$)에서 발생한 비단열 회전은 왕복한다고 지워지지 않는다. 복귀 연산자 $U_{\mathrm{back}} = U_A U_B$는 편도 연산자 $U_{\mathrm{out}} = U_B U_A$의 **순서만 뒤집힌 것**이지, 해밀토니안 부호가 반전된 역연산자 $U_{\mathrm{out}}^\dagger$가 아니기 때문이다. 따라서 $U_{\mathrm{round}} = U_{\mathrm{back}}U_{\mathrm{out}} = U_A U_B^2 U_A \neq I$로 회전이 누적된다(예제 4.3이 바로 그 실례다).

| 단열 / 유한 속도 왕복 시나리오 | 자기장 축 $\hat{\mathbf n}(t)$ 궤적 | 동적 위상 | 기하학적(베리) 위상 | 비단열 회전 |
|:---|:---|:---|:---|:---|
| **고정 축 왕복** | 단위구 한 점에 정지 ($\Omega=0$) | $2\theta_0$ 누적 | $0$ | $0$ |
| **변동 축 1D 동일 경로 (이상적 단열)** | 한 선분을 되짚어 복귀 ($\Omega=0$) | $2\theta_0$ 누적 | $0$ (상쇄) | $0$ ($\eta\to 0$) |
| **변동 축 2D 닫힌 루프 (이상적 단열)** | 단위구 폐곡선 형성 ($\Omega\neq 0$) | 누적됨 | $\Delta\gamma=\Omega$ 누적 | $0$ ($\eta\to 0$) |
| **변동 축 유한 속도 왕복 ($\eta>0$)** | 축 변화를 못 따라감 | 누적됨 | 비단열과 혼재 | 자동 상쇄 안 됨 ($U_A U_B^2 U_A\neq I$) |

### 반환점 $\pi$ 펄스 에코: 파울리 샌드위치 증명과 2D vs 3D 한계

단순히 같은 길을 되돌아오는 것만으로는 복귀 구간에서도 자기장 부호가 $+H$ 그대로여서 $U_{\mathrm{back}}\neq U_{\mathrm{out}}^\dagger$다. 반면 왕복의 반환점(중간 지점)에 $\pi$ 펄스를 끼워 넣으면, 파울리 반교환을 통해 복귀 구간의 해밀토니안 부호를 사실상 $-H$로 뒤집어 역연산자 $U_{\mathrm{out}}^\dagger$ 역할을 만들 수 있다. 임의의 단위축 $\hat{\mathbf n}$ 둘레 회전 연산자는 $(\hat{\mathbf n}\cdot\boldsymbol\sigma)^2=I$이므로 오일러 전개로 닫힌다.

$$
R_{\hat{\mathbf n}}(\theta)
= \exp\!\left(-i\frac{\theta}{2}(\hat{\mathbf n}\cdot\boldsymbol\sigma)\right)
= \cos\frac{\theta}{2}\,I - i\sin\frac{\theta}{2}\,(\hat{\mathbf n}\cdot\boldsymbol\sigma).
$$

따라서 $\theta=\pi$인 $\pi$ 펄스는 $X_\pi = R_x(\pi) = -i\sigma_x$, $Y_\pi = R_y(\pi) = -i\sigma_y$다(양자 회로의 Pauli-$X, Y$ 게이트와는 관측 불가능한 전역 위상 $-i$ 차이만 난다).

- **1차원 고정 축 왕복 $+$ 반환점 $X_\pi$ (동적 위상 완벽 상쇄):** 편도·복귀가 모두 $R_z(\theta_0)$일 때, 왼쪽에 항등행렬 $I=\sigma_x\sigma_x$를 끼워 넣고 반교환 $\sigma_x\sigma_z\sigma_x = -\sigma_z$를 적용하면 $R_z$ 각도의 부호가 뒤집힌다.
$$
R_z(\theta_0)(-i\sigma_x)R_z(\theta_0)
= (-i\sigma_x)\underbrace{\bigl(\sigma_x R_z(\theta_0)\sigma_x\bigr)}_{R_z(-\theta_0)}R_z(\theta_0)
= -i\sigma_x .
$$
  전진과 복귀의 동적 위상 $+\theta_0$과 $-\theta_0$이 정확히 상쇄되며, 3.2절 Hahn echo처럼 저주파 위상 잡음도 함께 되감긴다.
- **2차원 평면($xz$ 평면) 변동 축 왕복 $+$ 반환점 $Y_\pi$ (비단열 회전까지 완벽 상쇄):** 자기장 $\mathbf B(x)$가 $xz$ 평면 안에서만 변하면 모든 구간이 $R_x$와 $R_z$로만 이루어진다. 평면에 수직인 $Y_\pi=-i\sigma_y$를 반환점에 넣고 매 구간 경계마다 $I=\sigma_y\sigma_y$를 끼워 넣으면 $\sigma_y\sigma_x\sigma_y=-\sigma_x$와 $\sigma_y\sigma_z\sigma_y=-\sigma_z$가 동시에 성립한다. 예제 4.3의 $U_{\mathrm{out}}=R_x(\pi/4)R_z(\pi/4)$에 검산해 보자.
$$
U_{\mathrm{back}}(-i\sigma_y)U_{\mathrm{out}}
= (-i\sigma_y)\bigl[\sigma_y R_z(\tfrac{\pi}{4})\sigma_y\bigr]\bigl[\sigma_y R_x(\tfrac{\pi}{4})\sigma_y\bigr]R_x(\tfrac{\pi}{4})R_z(\tfrac{\pi}{4})
= (-i\sigma_y)R_z(-\tfrac{\pi}{4})R_x(-\tfrac{\pi}{4})R_x(\tfrac{\pi}{4})R_z(\tfrac{\pi}{4})
= -i\sigma_y .
$$
  가운데부터 차례로 상쇄되어 비단열 회전까지 $100\%$ 지워진다(그림 4.6(b)). 반면 같은 $xz$ 경로에 $X_\pi$를 잘못 넣으면 $\sigma_x\sigma_x\sigma_x=+\sigma_x$라 $R_x$가 상쇄되지 않고 오히려 두 배로 커져 충실도가 $50\%$로 떨어진다.
- **3차원 비틀림 경로의 한계:** 자기장 방향이 $x,y,z$ 세 성분을 모두 가지면 어떤 단일 파울리 $\pi$ 펄스도 세 축의 부호를 동시에 뒤집지 못하므로(그림 4.6(b) 보라색 막대 $75\%$), 단일 반환점 $\pi$ 펄스만으로는 일반적인 3차원 비단열 회전을 완전히 상쇄할 수 없다.

![**그림 4.6.** 왕복 셔틀링의 기하학적 위상과 반환점 $\pi$ 펄스 에코. (a) 단위구 위 자기장 축 $\hat{\mathbf n}(t)$의 궤적. 1D 동일 경로 왕복은 선분을 되짚어 입체각 $\Omega=0$이지만, 2D 닫힌 루프는 구면 8분원 $\Omega=\pi/2$를 둘러싸 베리 위상이 남는다. (b) 예제 4.3의 2D $xz$ 경로와 $R_y(\pi/4)$가 추가된 3D 경로에서 반환점 에코 펄스에 따른 목표 상태 복귀 충실도 비교.](figures/roundtrip-phases.png){#fig-roundtrip-phases}

### 실습 정리: 하나의 셔틀링을 네 가지 관측 기준으로 따로 평가하기

**예제 4.4. 같은 이동에 대한 네 가지 독립 검증 기준.** 1장의 점 사이 디튜닝 이동이나 이 장의 컨베이어 이동을 마쳤을 때, 실험 결과를 해석할 때는 다음 네 질문을 섞지 말고 각각 별도의 측정으로 확인해야 한다.

| 평가 단계 | 확인하는 물리량 | 대표 검증 방법 | 흔한 혼동 주의 |
|:---|:---|:---|:---|
| **1. 전하 이동 성공** | 전자가 목적지 양자점에 도착했는가 | 전하 센서 신호, 전하 펌핑 전류(1장 Mills 사례) | 도착 확인 $\neq$ 스핀·밸리 보존 |
| **2. 궤도·밸리 유지** | 바닥 궤도·바닥 밸리에 머물렀는가 | PSB 삼중항 누설(13.4절), 전하 들뜸 분광 | 전하 수 $1$ 유지 $\neq$ 계산 공간 유지 |
| **3. 도착 스핀 상태** | 점유율($P_\uparrow$)과 상대위상($\phi$)이 보존됐는가 | $Z$ 판독, 4위상 왕복 Ramsey, Hahn echo(6장 사례) | $P_\uparrow$ 일치 $\neq$ 중첩 위상 보존 |
| **4. 목표 논리 게이트** | 의도한 회전(예: $X_{\pi/2}, H$, CPhase)을 구현했는가 | Clifford RB, 2큐비트 상태 토모그래피(3·5장) | Clifford RB $\neq$ 단순 운반 충실도 |

다음 **5장**에서는 이 장에서 배운 컨베이어 이동과 두 가지 스핀 조작 원리—① 작은 진폭 주기 왕복의 공명 회전(그림 4.4(a)의 **컨베이어 EDSR**)과 ② 기울어진 자기장 축으로의 빠른 이동 후 세차(그림 4.3(b)의 **비단열 컨베이어 게이트**)—가 실제 실리콘 소자에서 어떻게 단일·2큐비트 게이트로 구현되는지 살펴본다.

~~~{=latex}
\Needspace{55mm}
~~~

## 이해 확인 (개념 점검)

1. **점 사이 순차 이동 대 컨베이어 이동.** 두 방식의 제어 원리와 주요 위험 요소를 비교하라. 컨베이어 퍼텐셜 $V(x,t)=-V_0\cos(kx-\omega_d t)$에서 공간 파장 $\lambda$와 셔틀링 거리 $L$의 차이, 그리고 파형 주파수 $\omega_d$가 스핀 라모어 주파수 $\omega_L$과 같아야 하는지 답하라.
2. **사인파, 파형 왜곡, 정전 무질서.** 컨베이어 제어선에 구형파 대신 사인파를 쓰는 물리적 이유 두 가지(대역폭·크로스토크)를 설명하라. 또 결정론적 파형 왜곡·고정 정전 무질서 웅덩이와 무작위 전하 잡음($1/f$)은 어떻게 다른가?
3. **전하 단열 대 스핀 비단열.** “전하는 잘 이동했는데 스핀은 의도적으로 뒤집을 수 있는가?”라는 질문에 전하·밸리 에너지 간격($\Delta E_{\mathrm{orb}}, E_{\mathrm{VS}}$), 스핀 단열 지표 $\eta(t)=\lvert\dot{\hat{\mathbf n}}\rvert/(2\omega_L)$, 그리고 실험실의 $\dot{\mathbf r}=\boldsymbol\omega_L\times\mathbf r$ 세차 원리를 연결해 답하라.
4. **$\eta(t)\ll 1$의 네 가지 한계.** 국소 지표 $\eta(t)\ll 1$이 전 구간에서 성립하더라도 최종 셔틀링 오차가 클 수 있는 이유 네 가지(다른 자유도 간격, 전체 경로 간섭, 공명 주기 구동·가속 엣지, 초기 중첩 상태)를 각각 예시와 함께 설명하라.
5. **고정 축 적분, 시간 순서, 공개 $f_L(x)$ 지도의 한계.** 이동 중 자기장 축 $\hat{\mathbf n}(t)$이 변할 때 왜 단순 스칼라 적분 $\theta=2\pi\int f_L[x(t)]\,dt$이 성립하지 않는지 교환자 $[H(t),H(t')]$로 설명하라. 또 공개된 위치별 라모어 주파수 표 $f_L(x)$만으로 실제 소자의 스핀 진화를 확정할 수 없는 이유 두 가지를 말하라.
6. **왕복 셔틀링 세 효과와 반환점 $\pi$ 펄스.** 같은 경로를 왕복할 때 동적 위상, 기하학적(베리) 위상, 비단열 회전은 각각 어떻게 달라지는가? 또 반환점 $\pi$ 펄스 에코가 1D 고정 축, 2D 평면($xz$) 변동 축, 3D 비틀림 축에서 각각 어떻게 작용하는지 설명하라.

~~~{=latex}
\newpage
~~~

## 계산 연습 문제

**문제 1. 컨베이어 이동 속도와 파형 주기.** 공간 파장이 $\lambda = 240\,\mathrm{nm}$인 4상 컨베이어에 $f_d = 12.5\,\mathrm{MHz}$의 사인파를 인가한다. (a) 우물 최솟점의 이동 속도 $v$를 $\mathrm{nm/ns}$와 $\mathrm{m/s}$ 단위로 구하라. (b) 거리 $L = 180\,\mathrm{nm}$를 이동하는 데 걸리는 시간 $T$와 파형 위상 변화 $\Delta(\omega_d t)$를 구하라. (c) 이 소자의 라모어 주파수가 $f_L = 60\,\mathrm{MHz}$라면 전하 이동이 정상 작동하는가?

**문제 2. 스핀 단열 지표 $\eta$와 임계 속도.** 거리 $12\,\mathrm{nm}$ 구간을 지나는 동안 자기장 축이 $60^\circ$($\pi/3\,\mathrm{rad}$)만큼 일정한 비율로 기울어지며, 그 구간의 라모어 주파수는 $f_L = 40\,\mathrm{MHz}$다. (a) 이동 속도 $v = 6.0\,\mathrm{nm/ns}$로 통과할 때 $\omega_L$, $\lvert\dot{\hat{\mathbf n}}\rvert$, 그리고 스핀 단열 지표 $\eta$를 구하라. (b) 스핀이 단열 조건 $\eta \le 0.05$를 만족하려면 이동 속도 $v$를 최대 얼마 이하로 낮추어야 하는가?

**문제 3. 고정 축 왕복 셔틀링의 동적 위상 적분.** 자기장 축이 $z$축으로 고정된 채널에서 $x=0$부터 $x=80\,\mathrm{nm}$까지 라모어 주파수가 $f_L(x)=40 + 0.25\,x\,\mathrm{MHz}$($x$는 $\mathrm{nm}$ 단위)로 선형 증가한다. 전자를 $x=0\to 80\,\mathrm{nm}\to 0$으로 대기 없이 등속 $v=0.80\,\mathrm{nm/ns}$로 왕복시킨다. (a) 공간 적분 $I=\int_0^{80} f_L(x)\,dx$($\mathrm{MHz\cdot nm}$)와 총 왕복 시간 $2T$를 구하라. (b) 왕복 동안 누적되는 총 동적 위상 $\theta_{\mathrm{round}}$($\mathrm{rad}$ 및 회전 바퀴 수)를 구하라.

**문제 4. 교환자 크기와 대칭 왕복 반례.** (a) 두 단위벡터 $\mathbf a = (0,0,1)$과 $\mathbf b = (\frac{1}{2}, 0, \frac{\sqrt 3}{2})$($30^\circ$ 기울어짐)에 대해 $[\mathbf a\cdot\boldsymbol\sigma,\,\mathbf b\cdot\boldsymbol\sigma]$를 계산하고 그 방향과 계수 크기를 구하라. (b) 편도 $U_{\mathrm{out}}=R_x(\pi/3)R_z(\pi/3)$, 복귀 $U_{\mathrm{back}}=R_z(\pi/3)R_x(\pi/3)$인 대칭 왕복 연산자 $U_{\mathrm{round}}=U_{\mathrm{back}}U_{\mathrm{out}}$을 바닥 상태 $|\downarrow\rangle$에 적용했을 때 최종 $P_\uparrow$를 구하고, 스칼라 적분 $R_z(4\pi/3)|\downarrow\rangle$의 예측과 비교하라.

**문제 5. 구면 입체각과 기하학적(베리) 위상.** 단열 셔틀링 동안 자기장 단위벡터 $\hat{\mathbf n}(t)$가 단위구 위에서 북극($\theta=0$) $\to$ 경도 $\phi=0$을 따라 $\theta=60^\circ$까지 하강 $\to$ 위도 $\theta=60^\circ$를 따라 $\phi=90^\circ$까지 이동 $\to$ 경도 $\phi=90^\circ$를 따라 북극으로 복귀하는 2차원 닫힌 루프를 그렸다. 구면 부채꼴의 입체각 공식 $\Omega = \Delta\phi\,(1-\cos\theta_{\max})$를 이용해 (a) 둘러싼 입체각 $\Omega$, 두 순간 고유상태의 베리 위상 $\gamma_\pm$, 그리고 상대 기하학적 위상 $\Delta\gamma$를 구하라. (b) 만약 북극에서 $(\theta=60^\circ,\phi=0)$까지 내려갔다가 같은 선분을 거꾸로 되짚어 복귀하는 1차원 왕복이라면 $\Omega$는 얼마인가?

**문제 6. 반환점 $\pi$ 펄스 에코의 파울리 샌드위치 검산.** 예제 4.3의 2차원 $xz$ 경로 $U_{\mathrm{out}}=R_x(\pi/4)R_z(\pi/4)$, $U_{\mathrm{back}}=R_z(\pi/4)R_x(\pi/4)$의 반환점에 $Y_\pi=-i\sigma_y$ 대신 **$X_\pi=-i\sigma_x$를 잘못 삽입**했다. (a) 항등행렬 $I=\sigma_x\sigma_x$를 끼워 넣어 $U_{\mathrm{back}}(-i\sigma_x)U_{\mathrm{out}}$을 간단히 정리하라. (b) 초기 상태 $|\downarrow\rangle$에서 출발할 때 이상적 에코 목표 상태($|\uparrow\rangle$)에 도달할 확률 $P_\uparrow$를 구하고, 왜 $Y_\pi$와 달리 실패하는지 설명하라.

**문제 7. $\eta\ll 1$에서의 공명 주기 구동(5장 예고).** $f_L=40\,\mathrm{MHz}$인 스핀의 자기장 축이 $\theta(t)=\theta_0\cos(2\pi f_{\mathrm{drive}}t)$로 작게 왕복한다($\theta_0=0.08\,\mathrm{rad}$). (a) 공명 조건 $f_{\mathrm{drive}}=f_L$에서 최대 국소 단열 지표 $\eta_{\max}=\theta_0/2$를 구하라. (b) 회전파 근사에서 유효 횡구동 라비 각주파수가 $\Omega_R\simeq\omega_L\theta_0/2$일 때, 스핀이 $|\downarrow\rangle\to|\uparrow\rangle$로 완전히 뒤집히는 데 걸리는 시간 $t_\pi=\pi/\Omega_R=1/(f_L\theta_0)$와 필요한 왕복 횟수 $N=f_L t_\pi$를 구하라.

## 이해 확인 해설

**1번 해설.**
- **두 방식 비교:** 점 사이 순차 이동은 인접 정적 양자점의 배리어와 디튜닝을 한 쌍씩 순차 조절하며, 작은 회피 교차 누설과 점 수에 비례하는 보정 부담이 크다. 컨베이어 이동은 4상 위상차 사인파로 진행파 퍼텐셜 최솟점을 연속 이동시켜 배선 확장에 유리하지만, 우물 깊이·속도 한계, 파형 왜곡, 고정 정전 무질서 웅덩이를 관리해야 한다. 위치별 제만($f_L,\hat{\mathbf n}$) 및 밸리($E_{\mathrm{VS}},\phi_v$) 변화와 전하 잡음은 두 방식 모두에 공통인 위험이다.
- **$\lambda$ 대 $L$ 및 $\omega_d\neq\omega_L$:** 공간 파장 $\lambda=2\pi/k$는 4개 게이트가 이루는 반복 주기이고, 실제 셔틀링 거리 $L$은 파형을 돌리는 위상 총량에 따라 $\lambda$보다 작을 수도 클 수도 있다. $\omega_d$는 우물 이동 속도 $v=\omega_d/k$를 정하는 전기 파형 주파수이므로 전하 운반을 위해 스핀 라모어 주파수 $\omega_L$과 같을 필요가 전혀 없다.

**2번 해설.**
- **사인파를 쓰는 이유:** 구형파는 직각 모서리를 유지하기 위해 $3f_d, 5f_d, 7f_d,\dots$의 강한 고차 고조파를 포함해 냉동기 케이블·필터의 대역폭 부담을 키우고, 정전 용량 결합($I=C\,dV/dt$)을 통해 옆 게이트·센서로의 고주파 크로스토크와 궤도 여기를 유발한다. 사인파는 기본 주파수 하나만 써서 매끄러운 우물을 유지한다.
- **결정론적 왜곡·정전 무질서 대 전하 잡음:** 진폭 불균형, $90^\circ$ 위상 오차, 임피던스 불일치 반사에 의한 파형 왜곡과 계면 고정 결함에 의한 정전 무질서 웅덩이는 하드웨어·소자에 고정되어 매 시행 똑같이 재현되는 **결정론적** 효과다. 반면 $1/f$ 전하 잡음은 결함이 시간에 따라 무작위로 바뀌며 시행마다 다르게 퍼텐셜을 흔드는 **확률적** 잡음이다.

**3번 해설.**
- **전하 단열 $+$ 스핀 비단열 가능:** 전하의 에너지 간격($E_{\mathrm{VS}}\sim 100\,\mu\mathrm{eV}$, $\Delta E_{\mathrm{orb}}\sim 1\,\mathrm{meV}$)은 저자기장 스핀의 제만 간격($E_Z\sim 0.15\,\mu\mathrm{eV}$)보다 수백–수천 배 크다. 따라서 이동 속도를 적당히 빠르게 잡으면 전하는 바닥 궤도·밸리 우물을 단열적으로 따라가면서, 스핀 쪽에서는 $\eta=\lvert\dot{\hat{\mathbf n}}\rvert/(2\omega_L)\sim 1$이 되어 새 자기장 축을 따라가지 못하게 만들 수 있다.
- **세차 시작 원리:** 도착 순간 원래 방향을 유지한 스핀 블로흐 벡터 $\mathbf r$과 기울어진 새 자기장 축 $\boldsymbol\omega_L=\frac{g\mu_B}{\hbar}\mathbf B$ 사이에 각도가 벌어져 $\dot{\mathbf r}=\boldsymbol\omega_L\times\mathbf r\neq\mathbf 0$이 되므로, 그 기울어진 축 주위로 라모어 세차가 시작되며 대기 시간 조절로 원하는 회전 게이트를 만들 수 있다.

**4번 해설.**
- ① **다른 에너지 간격:** 스핀 $\eta$는 $E_Z$만 보므로 $E_{\mathrm{VS}}\approx E_Z$ 스핀–밸리 핫스폿이나 작은 $E_{\mathrm{VS}}$ 포켓에서의 누설을 잡지 못한다.
- ② **전체 경로 간섭:** 국소 $\eta$가 같더라도 중간 동적 위상에 따라 비단열 진폭들이 보강하거나 $0$으로 상쇄된다(그림 4.4(b)).
- ③ **공명 주기 구동·가속 엣지:** 작은 각도 왕복은 전 구간 $\eta\ll 1$이지만 왕복 주파수가 $f_L$과 맞으면 매 주기 오차가 보강 누적되어 스핀이 완전히 뒤집힌다(그림 4.4(a)). 출발·정지 시 급가속 엣지도 고주파 전이를 만든다.
- ④ **초기 중첩 상태:** 고유상태 점유율이 보존되어도, 중첩 상태는 동적 위상 오차나 저주파 잡음에 의한 탈위상으로 충실도가 크게 떨어질 수 있다.

**5번 해설.**
- **비가환성과 시간 순서:** $[H(t),H(t')]=i\frac{\hbar^2\omega_L(t)\omega_L(t')}{2}(\hat{\mathbf n}(t)\times\hat{\mathbf n}(t'))\cdot\boldsymbol\sigma$이므로 자기장 방향 $\hat{\mathbf n}(t)$이 변하면 서로 다른 시각의 해밀토니안이 가환하지 않는다. 따라서 스칼라 적분 $\exp(-i\frac{\theta}{2}\sigma_z)$이 성립하지 않고 시간 순서 곱 $\mathcal T\exp(-\frac{i}{\hbar}\int H\,dt)$이 필요하다(예제 4.3에서 $P_\uparrow=0.5$ 대 $0$의 차이).
- **공개 $f_L(x)$ 지도의 두 가지 한계:** ① $f_L(x)$는 자기장의 **크기** 정보일 뿐 각 위치의 **벡터 방향 $\hat{\mathbf n}(x)$**이 빠져 있다. ② 정지 끝점 대기 진동에서 얻은 $f_L(x)$ 표에는 실제 이동 중 파형 왜곡·가속을 포함한 **순간 궤적 $x(t)$** 정보도 들어 있지 않다.

**6번 해설.**
- **왕복 세 효과:** 동적 위상은 시간 $dt>0, f_L>0$이므로 갈 때와 올 때가 더해져 $2\theta_0$가 된다. 기하학적(베리) 위상은 단위구 폐곡선 입체각 $\Omega$의 절반($\Delta\gamma=\Omega$)이므로 1D 동일 경로 단열 왕복에서는 $\Omega=0$으로 상쇄되고, 2D 닫힌 루프에서는 남는다. 유한 속도에서 발생한 비단열 회전은 복귀가 역연산자 $U_{\mathrm{out}}^\dagger$가 아니라 순서만 뒤집힌 $U_A U_B$이므로 자동 상쇄되지 않는다($U_A U_B^2 U_A\neq I$).
- **반환점 $\pi$ 펄스 에코:** 1D 고정 축($z$)에서는 $X_\pi$가 $\sigma_x\sigma_z\sigma_x=-\sigma_z$로 동적 위상을 완벽히 상쇄한다. 2D 평면($xz$) 변동 축에서는 평면에 수직인 $Y_\pi$가 $\sigma_x, \sigma_z$ 둘 다 부호를 뒤집어 비단열 회전까지 완벽히 상쇄한다. 그러나 3D 비틀림 경로에서는 어떤 단일 파울리 $\pi$ 펄스도 세 축을 동시에 반전하지 못해 완전 상쇄가 불가능하다.

~~~{=latex}
\newpage
~~~

## 계산 연습 문제 풀이

**문제 1 풀이.**
(a) 컨베이어 이동 속도는 $v = f_d\lambda$이므로
$$
v = (12.5\times 10^6\,\mathrm s^{-1})(240\times 10^{-9}\,\mathrm m) = 3.0\,\mathrm{m/s} = 3.0\,\mathrm{nm/ns}.
$$
(b) 거리 $L=180\,\mathrm{nm}$ 이동 시간은 $T = L/v = 180/3.0 = 60\,\mathrm{ns}$다. 이동 거리가 $180/240 = 0.75$파장이므로 파형 위상 변화는 $\Delta(\omega_d t) = 2\pi(0.75) = 1.5\pi\,\mathrm{rad}$($270^\circ$, 게이트 3칸 전진)다.
(c) 정상 작동한다. 컨베이어의 전하 운반은 퍼텐셜 최솟점을 미는 전기 파형 $f_d$로 이루어지며, 스핀 라모어 주파수 $f_L=60\,\mathrm{MHz}$와 일치할 필요가 없다.

**문제 2 풀이.**
(a) $f_L = 40\,\mathrm{MHz} = 0.040\,\mathrm{ns}^{-1}$이므로 $\omega_L = 2\pi(0.040) \simeq 0.2513\,\mathrm{rad/ns}$다. $v=6.0\,\mathrm{nm/ns}$로 $12\,\mathrm{nm}$를 통과하는 시간은 $\Delta t = 12/6.0 = 2.0\,\mathrm{ns}$이므로 축 회전 속력과 스핀 단열 지표는
$$
\lvert\dot{\hat{\mathbf n}}\rvert = \frac{\pi/3\,\mathrm{rad}}{2.0\,\mathrm{ns}} = \frac{\pi}{6}\,\mathrm{rad/ns} \simeq 0.5236\,\mathrm{rad/ns},
\qquad
\eta = \frac{\lvert\dot{\hat{\mathbf n}}\rvert}{2\omega_L} = \frac{0.5236}{2(0.2513)} \simeq 1.04 .
$$
$\eta\approx 1$이므로 스핀은 비단열 영역에 들어간다.
(b) $\eta = \frac{v\,(\pi/3)/12}{2\omega_L} \le 0.05$를 $v$에 대해 풀면
$$
v \le 0.10\,\omega_L\,\frac{12}{\pi/3}
= 0.10\,(2\pi\times 0.040\,\mathrm{ns}^{-1})\,\frac{36\,\mathrm{nm}}{\pi}
= 0.288\,\mathrm{nm/ns}\;(0.288\,\mathrm{m/s}).
$$

**문제 3 풀이.**
(a) $x=0$에서 $f_L(0)=40\,\mathrm{MHz}$, $x=80\,\mathrm{nm}$에서 $f_L(80)=60\,\mathrm{MHz}$(평균 $50\,\mathrm{MHz}$)이므로
$$
I = \int_0^{80}(40 + 0.25\,x)\,dx = \frac{40+60}{2}\times 80 = 4000\,\mathrm{MHz\cdot nm}.
$$
편도 시간은 $T = 80/0.80 = 100\,\mathrm{ns}$이므로 총 왕복 시간은 $2T = 200\,\mathrm{ns}$다.
(b) 고정 축 등속 왕복의 총 동적 위상은($1\,\mathrm{MHz\cdot ns}=10^{-3}$)
$$
\theta_{\mathrm{round}} = \frac{4\pi\times 10^{-3}}{v}\,I
= \frac{4\pi\times 10^{-3}}{0.80}\times 4000
= 20\pi\,\mathrm{rad} \simeq 62.83\,\mathrm{rad},
$$
즉 정확히 $10.0$바퀴에 해당한다(검산: 평균 $50\,\mathrm{MHz}\times 200\,\mathrm{ns} = 10$바퀴).

**문제 4 풀이.**
(a) 외적 $\mathbf a\times\mathbf b = (0,0,1)\times(\frac{1}{2},0,\frac{\sqrt 3}{2}) = (0, +\frac{1}{2}, 0) = \frac{1}{2}\hat{\mathbf y}$다. 교환자 항등식 $[\mathbf a\cdot\boldsymbol\sigma,\,\mathbf b\cdot\boldsymbol\sigma] = 2i(\mathbf a\times\mathbf b)\cdot\boldsymbol\sigma$에 대입하면
$$
[\mathbf a\cdot\boldsymbol\sigma,\,\mathbf b\cdot\boldsymbol\sigma] = i\sigma_y
$$
로, 방향은 $+y$축이고 계수 크기는 $1$이다.
(b) $U_{\mathrm{round}} = R_z(\pi/3)R_x(2\pi/3)R_z(\pi/3)$를 바닥 상태 $|\downarrow\rangle$(남극 $(0,0,-1)$)에 적용하자. 첫 $R_z(\pi/3)$는 남극을 유지하고, 가운데 $R_x(2\pi/3)$는 남극을 $x$축 둘레로 $120^\circ$ 돌려 $z$좌표를 $-\cos(120^\circ)=+1/2$로 옮기며, 마지막 $R_z(\pi/3)$는 $z$좌표를 바꾸지 않는다. 블로흐 $z$좌표 $\langle\sigma_z\rangle = P_\uparrow - P_\downarrow = +1/2$이므로
$$
P_\uparrow = \frac{1 + \langle\sigma_z\rangle}{2} = \frac{1 + 1/2}{2} = \frac{3}{4} = 0.75\;(= \sin^2(\pi/3)).
$$
반면 스칼라 적분 모형 $R_z(4\pi/3)|\downarrow\rangle$은 $P_\uparrow = 0$을 예측해 완전히 어긋난다.

**문제 5 풀이.**
(a) $\Delta\phi = \pi/2$, $\theta_{\max}=60^\circ$($\cos 60^\circ = 1/2$)를 입체각 공식에 대입하면
$$
\Omega = \frac{\pi}{2}\!\left(1 - \frac{1}{2}\right) = \frac{\pi}{4}\,\mathrm{rad} \simeq 0.785\,\mathrm{rad}.
$$
따라서 두 순간 고유상태가 얻는 베리 위상은 $\gamma_+ = -\Omega/2 = -\pi/8\,\mathrm{rad}$, $\gamma_- = +\Omega/2 = +\pi/8\,\mathrm{rad}$이며, 상대 기하학적 위상은 $\Delta\gamma = \gamma_- - \gamma_+ = \Omega = \pi/4\,\mathrm{rad}$다.
(b) 1차원 동일 경로 왕복에서는 단위구 위 한 선분을 내려갔다가 그대로 되짚어 올라오므로 둘러싼 면적 $\Omega = 0$, 즉 기하학적 위상이 완전히 상쇄된다.

**문제 6 풀이.**
(a) $I=\sigma_x\sigma_x$를 구간 경계마다 끼워 넣고 $\sigma_x\sigma_z\sigma_x = -\sigma_z$, $\sigma_x\sigma_x\sigma_x = +\sigma_x$를 적용한다.
$$
\begin{aligned}
U_{\mathrm{back}}(-i\sigma_x)U_{\mathrm{out}}
&= (-i\sigma_x)\bigl[\sigma_x R_z(\tfrac{\pi}{4})\sigma_x\bigr]\bigl[\sigma_x R_x(\tfrac{\pi}{4})\sigma_x\bigr]R_x(\tfrac{\pi}{4})R_z(\tfrac{\pi}{4}) \\
&= (-i\sigma_x)\,R_z(-\tfrac{\pi}{4})\,R_x(\tfrac{\pi}{4})R_x(\tfrac{\pi}{4})\,R_z(\tfrac{\pi}{4})
= (-i\sigma_x)\,R_z(-\tfrac{\pi}{4})\,R_x(\tfrac{\pi}{2})\,R_z(\tfrac{\pi}{4}).
\end{aligned}
$$
(b) 바닥 상태 $|\downarrow\rangle$에 오른쪽부터 작용시키면 $R_z(\pi/4)$는 남극 유지, $R_x(\pi/2)$는 적도면 $+y$로 이동, $R_z(-\pi/4)$는 적도면 위 유지, 마지막 $-i\sigma_x$도 적도면 위 벡터를 적도면 안에 남긴다($z$좌표 $0$). 따라서 목표 상태 $|\uparrow\rangle$ 복귀 확률은 $P_\uparrow = 0.50$($50\%$)에 그친다. $X_\pi$는 $z$축 회전은 반전하지만 자기 자신과 같은 $x$축 회전 $R_x$는 반전하지 못하고 오히려 두 배로 누적시키기 때문에 실패한다.

**문제 7 풀이.**
(a) $\theta(t)=\theta_0\cos(\omega_L t)$에서 $\lvert\dot{\hat{\mathbf n}}\rvert_{\max} = \theta_0\omega_L$이므로
$$
\eta_{\max} = \frac{\theta_0\omega_L}{2\omega_L} = \frac{\theta_0}{2} = \frac{0.08}{2} = 0.04 \ll 1.
$$
(b) 유효 라비 주파수 $f_R = \Omega_R/(2\pi) = f_L\theta_0/2$에서 $\pi$ 펄스 시간과 왕복 횟수는
$$
t_\pi = \frac{1}{2f_R} = \frac{1}{f_L\theta_0} = \frac{1}{(0.040\,\mathrm{ns}^{-1})(0.08)} = 312.5\,\mathrm{ns},
\qquad
N = f_L t_\pi = \frac{1}{\theta_0} = \frac{1}{0.08} = 12.5
$$
회다. 전 구간에서 $\eta\le 0.04\ll 1$이지만 공명 주기 구동이 $12.5$회 누적되면 스핀이 완전히 뒤집힌다.

~~~{=latex}
\Needspace{58mm}
~~~

## 참고문헌

1. A. R. Mills et al., “Shuttling a single charge across a one-dimensional array of silicon quantum dots,” *Nat. Commun.* **10**, 1063 (2019). [DOI](https://doi.org/10.1038/s41467-019-08970-z)
2. I. Seidler et al., “Conveyor-mode single-electron shuttling in Si/SiGe for a scalable quantum computing architecture,” *npj Quantum Inf.* **8**, 100 (2022). [DOI](https://doi.org/10.1038/s41534-022-00615-2)
3. V. Langrock et al., “Blueprint of a scalable spin qubit shuttle device for coherent mid-range qubit transfer in disordered Si/SiGe/SiO$_2$,” *PRX Quantum* **4**, 020305 (2023). [DOI](https://doi.org/10.1103/PRXQuantum.4.020305)
4. M. De Smet, Y. Matsumoto et al., “High-fidelity single-spin shuttling in silicon,” *Nat. Nanotechnol.* **20**, 866–872 (2025). [DOI](https://doi.org/10.1038/s41565-025-01920-5)
5. D. M. Tong et al., “Quantitative conditions do not guarantee the validity of the adiabatic approximation,” *Phys. Rev. Lett.* **95**, 110407 (2005). [DOI](https://doi.org/10.1103/PhysRevLett.95.110407)
6. M. V. Berry, “Quantal phase factors accompanying adiabatic changes,” *Proc. R. Soc. Lond. A* **392**, 45–57 (1984). [DOI](https://doi.org/10.1098/rspa.1984.0023)
