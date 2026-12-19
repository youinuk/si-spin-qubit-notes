---
title: "컨베이어 위에서 스핀 게이트 구현하기"
lang: ko-KR
footer: "실리콘 양자점과 스핀 큐비트 / 1부 5장"
---

# 5장. 컨베이어 위에서 스핀 게이트 구현하기

4장에서는 컨베이어 퍼텐셜로 전자를 옮길 때 전하 단열성과 스핀 단열성 $\eta(t)$가 어떻게 분리되는지 살펴보았다. 보통 셔틀링은 스핀 정보를 그대로 운반하는 통로로 생각하지만, 관점을 바꾸면 **전자의 공간 이동 자체를 단일·두 스핀 게이트의 제어 손잡이**로 쓸 수 있다. 정지 양자점마다 고주파 마이크로파 안테나나 개별 공명 주파수 펄스를 보내는 대신, 컨베이어 파형의 속도·주기·끝점 대기 시간을 조절해 스핀 회전을 일으키는 것이다.

이 장에서는 먼저 **주기적 자기장 구조 $\mathbf B(X)$**가 전자의 등속 이동 $X(t)=vt$를 통해 어떻게 시간 의존 교류 구동($f_d=v/\Lambda$)으로 바뀌는지 유도해 2장의 공명 구동과 연결한다. 이어서 컨베이어 위에서 단일 스핀 게이트를 구현하는 두 대표 메커니즘인 **공명 컨베이어 EDSR**과 **비단열 컨베이어 게이트**를 펄스열과 수치 모형으로 비교하고, 횡방향 기울기 $b_\perp$가 11.3절의 합성 스핀–밸리 결합과 어떻게 맞물리는지 짚는다. 마지막으로 이동하는 큐비트를 다른 정지 큐비트에 접근시켜 구현하는 **이동 기반 2큐비트 게이트(CPhase·제어 회전·SWAP)**와, 실험 보고 수치(Clifford RB)를 전하 운반 성공률·위상 보존율과 구분해 읽는 기준을 정리한다. 스핀 기저와 부호 규약은 1–4장 및 [부록 B.1](../../appendices/B/appendixB.ko.md#sec-b-bases)과 동일하게 $(\lvert\uparrow\rangle,\lvert\downarrow\rangle)$, $\lvert 0\rangle\equiv\lvert\downarrow\rangle$, $\lvert 1\rangle\equiv\lvert\uparrow\rangle$, $H_Z=+(E_Z/2)\sigma_z$를 유지한다.

## 5.1 주기적 자기장과 유효 구동 주파수 $f_d = v/\Lambda$ {#sec-periodic-field}

### 공간의 주기가 시간의 구동 주파수로 바뀌는 원리

2.3절의 정지 양자점 EDSR에서는 미세자석 기울기 위에서 전자를 $1\,\mathrm{nm}$ 이하로 작게 흔들어 교류 횡자기장을 만들었다. [1] 이제 공간 주기 $\Lambda$로 반복되는 정적 횡자기장 구조 $\mathbf B(X)$ 위를 컨베이어 전자가 일정한 속도 $v$로 달리는 상황을 생각하자(그림 5.1). [2]

$$
\mathbf B(X) = B_0\hat{\mathbf z} + B_1\cos\!\left(\frac{2\pi X}{\Lambda}\right)\hat{\mathbf x}.
$$

실험실에서는 자기장이 시간에 대해 완전히 정적이다. 그러나 전자가 등속 궤적 $X(t)=X_0 + vt$를 따라 이동하면, 전자의 정지 좌표계에서 체감하는 자기장은 시간에 따라 진동하는 교류 횡자기장이 된다.

$$
\mathbf B[X(t)] = B_0\hat{\mathbf z} + B_1\cos\!\left(2\pi f_d t + \phi_0\right)\hat{\mathbf x},
\qquad
f_d = \frac{v}{\Lambda},
\qquad
\phi_0 = \frac{2\pi X_0}{\Lambda}.
$$

이 식은 2.3절에서 다룬 정지 양자점의 실험실 해밀토니안 $H_{\mathrm{lab}} = \frac{\hbar\omega_L}{2}\sigma_z + \hbar\Omega\cos(\omega_d t + \phi_0)\sigma_x$($\Omega=g\mu_B B_1/(2\hbar)$)와 **수학적으로 완전히 동일**하다. 따라서 2장의 회전 좌표계 변환과 회전파 근사(RWA)가 그대로 적용된다.

- **공명 속도 조건:** 유효 구동 주파수 $f_d = v/\Lambda$가 스핀의 라모어 주파수 $f_L = g\mu_B B_0/h$와 일치하는 속도에서 공명 스핀 회전이 일어난다.
$$
v_{\mathrm{res}} = f_L \Lambda .
$$
- **회전각과 회전축($X$ 대 $Y$):** 선형 진동 횡자기장 진폭이 $B_1$이므로 공명 라비 주파수는 $f_R = g\mu_B B_1/(2h)$이고, $\pi$ 회전에 걸리는 시간과 거리는 각각 $t_\pi = 1/(2f_R)$, $L_\pi = v_{\mathrm{res}} t_\pi$다. 또한 2–3장에서 마이크로파 파형의 시간 위상 $\phi_{\mathrm{mw}}$가 회전축을 정했듯, 여기서는 **주기 자기장 구간에 진입하는 시점(또는 컨베이어 파형의 시작 위상 $\phi_0$)**이 기준 라모어 시계에 대해 갖는 위상차가 회전 좌표계의 가로축($X$ 대 $Y$)을 정한다.

![**그림 5.1.** 주기적 횡자기장 위 등속 이동에 의한 공간–시간 구동 변환(예제 5.1). (a) 공간 주기 $\Lambda=200\,\mathrm{nm}$, 진폭 $B_1=0.25\,\mathrm{mT}$인 정적 횡자기장 $B_\perp(X)$. (b) 등속 이동 $X(t)=vt$에서 전자가 느끼는 시간 구동 $B_\perp[X(t)]$. $v=10\,\mathrm{m/s}$이면 $f_d=v/\Lambda=50\,\mathrm{MHz}$로 공명에 맞고, $v=14\,\mathrm{m/s}$이면 $70\,\mathrm{MHz}$로 어긋난다.](figures/periodic-field-drive.png){#fig-periodic-drive}

**예제 5.1. 주기 $\Lambda=200\,\mathrm{nm}$에서 속도 $v$로 공명 맞추기.** 라모어 주파수가 $f_L=50\,\mathrm{MHz}$인 실리콘 전자($g=2$)가 공간 주기 $\Lambda=200\,\mathrm{nm}$, 횡자기장 진폭 $B_1=0.25\,\mathrm{mT}$인 주기 자기장 위를 달린다.
- **공명 속도:** $v_{\mathrm{res}} = f_L\Lambda = (50\times 10^{-3}\,\mathrm{ns}^{-1})(200\,\mathrm{nm}) = 10.0\,\mathrm{nm/ns}$($10.0\,\mathrm{m/s}$). 이 속도에서 유효 구동 주기 $1/f_d = 20\,\mathrm{ns}$가 스핀의 라모어 주기와 정확히 맞는다(그림 5.1(b)).
- **$\pi$ 펄스 시간과 이동 거리:** $g\mu_B/h \simeq 28.0\,\mathrm{GHz/T}$에서
$$
f_R = \frac{g\mu_B B_1}{2h} \simeq \frac{28.0\,\mathrm{GHz/T}\times 0.25\times 10^{-3}\,\mathrm T}{2} \simeq 3.50\,\mathrm{MHz},
\qquad
t_\pi = \frac{1}{2f_R} \simeq 143\,\mathrm{ns}.
$$
  그 동안 전자는 $L_\pi = v_{\mathrm{res}} t_\pi \simeq 1430\,\mathrm{nm}$($7.14$주기)를 달리며 스핀을 완전히 뒤집는다. 만약 속도를 $v=14\,\mathrm{m/s}$로 바꾸면 $f_d=70\,\mathrm{MHz}$가 되어 공명에서 $20\,\mathrm{MHz}$ 벗어나므로($\lvert f_L-f_d\rvert \gg f_R$) 스핀 반전이 억제된다.

4.1절에서 배운 컨베이어 속도 공식 $v = f_{\mathrm{conv}}\lambda_{\mathrm{conv}}$와 결합하면 $f_d = f_{\mathrm{conv}}(\lambda_{\mathrm{conv}}/\Lambda)$가 된다. 컨베이어 파형 주파수 자체는 $\lambda_{\mathrm{conv}}$와 $\Lambda$의 비율만큼 $f_L$과 다를 수 있으며, 핵심은 언제나 **전자가 체감하는 횡자기장 변조 주파수 $f_d$가 $f_L$에 맞는가**다.

## 5.2 공명 컨베이어 EDSR {#sec-conveyor-edsr}

### 횡기울기 위 왕복 운동과 경로 평균 주파수 공명

칩 위에 수 마이크로미터짜리 주기 자석 배열을 깔지 않더라도, **단일 미세자석의 횡방향 자기장 기울기 $b_\perp = \partial B_\perp/\partial X$ 위에서 전자를 컨베이어로 주기적으로 왕복**시키면 똑같은 공명 구동을 얻을 수 있다. 이것이 **공명 컨베이어 EDSR(conveyor EDSR)**이다. [3]

전자가 왕복 주기 $T_{\mathrm{rt}}$(왕복 주파수 $f_{\mathrm{rt}}=1/T_{\mathrm{rt}}$)로 진폭 $A_x$만큼 앞뒤로 오가며 $X(t) = X_0 + A_x\cos(2\pi f_{\mathrm{rt}} t + \phi_0)$를 그린다고 하자(그림 5.2(a)). 선형 기울기와 소진폭 변조 근사에서는 전자가 느끼는 횡방향 교류 자기장의 기본파 진폭이 $B_1 = \lvert b_\perp\rvert A_x$가 된다.

- **정지 EDSR과 다른 점:** 정지 양자점 EDSR에서는 전자를 한 양자점 안에서 $A_x\sim 0.5\text{--}1\,\mathrm{nm}$만 흔들 수 있어 큰 $b_\perp$가 필요하지만, 컨베이어 EDSR에서는 컨베이어 우물 자체를 수십–수백 $\mathrm{nm}$ 왕복시키므로 훨씬 완만한 $b_\perp$로도 수 $\mathrm{MHz}$의 라비 주파수를 얻을 수 있다.
- **공명 조건과 Rabi chevron:** 이동 경로 위에서 라모어 주파수 $f_L(X)$가 위치마다 변할 때, 왕복 주파수 $f_{\mathrm{rt}}$가 **경로 위 시간 평균 라모어 주파수 $\bar f_L = \frac{1}{T_{\mathrm{rt}}}\int_0^{T_{\mathrm{rt}}} f_L[X(t)]\,dt$**에 맞으면 공명이 일어난다. 왕복 횟수 $N_{\mathrm{rt}}$와 왕복 주파수 $f_{\mathrm{rt}}$(또는 주기 $T_{\mathrm{rt}}$)를 함께 쓸면 2장 그림 2.4(b)와 닮은 **Rabi chevron** 무늬가 나타난다(그림 5.2(b)). 단, 왕복 폭이 넓어져 종방향 자기장 변조($b_\parallel A_x$)가 $f_{\mathrm{rt}}$에 견줄 만큼 커지면 주파수 변조(FM) 효과로 유효 라비 진폭이 재규격화되고 고조파 공명($n f_{\mathrm{rt}}\approx\bar f_L$)도 열릴 수 있다.
- **해석의 경계선(중요):** 경로 평균 주파수 $\bar f_L$이 공명 중심 위치를 잘 설명한다고 해서, 회전 전체를 스칼라 위상 모형으로 검증했다고 말할 수는 없다. 공명 위치는 종방향 크기 평균 $\bar f_L$이 정하지만, **실제로 스핀을 뒤집는 회전의 핵심 원천은 횡방향 자기장 성분 $B_\perp[X(t)]$**다.

![**그림 5.2.** 공명 컨베이어 EDSR의 왕복 궤적과 Rabi chevron(RWA 교육용 모형). (a) $A_x=20\,\mathrm{nm}$(왕복 폭 $40\,\mathrm{nm}$), $b_\perp=0.025\,\mathrm{mT/nm}$에서 궤적 $X(t)$와 유효 횡자기장 $B_\perp[X(t)]$($B_1=0.50\,\mathrm{mT}$). (b) 경로 평균 $\bar f_L=120\,\mathrm{MHz}$, $f_R=7.0\,\mathrm{MHz}$에서의 RWA Rabi chevron $P_\uparrow(N_{\mathrm{rt}}, f_{\mathrm{rt}})$(Bloch–Siegert 이동 $f_R^2/(4\bar f_L)\simeq 0.10\,\mathrm{MHz}$ 생략). 공명($f_{\mathrm{rt}}=120\,\mathrm{MHz}$)에서 약 $N_{\mathrm{rt}}\simeq 8.6$회 왕복($t_\pi\simeq 71.4\,\mathrm{ns}$)만에 스핀이 완전히 뒤집힌다.](figures/conveyor-edsr-chevron.png){#fig-conveyor-edsr}

**실제 소자 사례와 수치 규모.** De Smet·Matsumoto 등의 $^{28}\mathrm{Si}/\mathrm{SiGe}$ 6점 소자(코발트 미세자석, Q2 컨베이어 구동)에서는 왕복 거리 $219\,\mathrm{nm}$, 공명 주파수 약 $120\,\mathrm{MHz}$($T_{\mathrm{rt}}\simeq 8.33\,\mathrm{ns}$) 조건에서 왕복 횟수와 주기에 따른 뚜렷한 Rabi chevron을 관측하고, 이를 바탕으로 단일 큐비트 Clifford RB 충실도 $99.84\pm 0.01\%$를 보고했다(Fig. 2). [3] 이 조건의 평균 이동 속력은 약 $53\,\mathrm{m/s}$로, 실리콘의 음향 음속($\sim 8400\,\mathrm{m/s}$)보다 두 자릿수 이상 낮아 음향 포논 방출 문턱 아래에서 동작한다.

### 11.3절 연결: 횡기울기 $b_\perp$와 합성 스핀–밸리 결합의 트레이드오프

2.3절과 11.3절에서 보듯, 국소 스핀 축에 수직인 기울기 $b_\perp$는 두 가지 역할을 동시에 수행한다.

1. **구동 속도(장점):** $B_1 = \lvert b_\perp\rvert A_x$이므로 라비 주파수 $f_R \propto \lvert b_\perp\rvert A_x$.
2. **합성 스핀–밸리 결합(위험):** 11.3절에서 유도하듯 계면 계단이나 무질서로 밸리 간 위치 행렬원소 $\langle g\mid\xi\mid e\rangle$가 $0$이 아니면, 같은 횡기울기가 스핀–밸리 플립플롭 결합 $\lvert M_{\mathrm{syn}}\rvert = \frac{g\mu_B}{2}\lvert b_\perp\langle g\mid\xi\mid e\rangle\rvert$을 만든다.

정지 양자점 EDSR에서 $A_x = 1.0\,\mathrm{nm}$로 $B_1=0.50\,\mathrm{mT}$($f_R=7.0\,\mathrm{MHz}$)를 얻으려면 $b_\perp=0.50\,\mathrm{mT/nm}$가 필요해 $\lvert\langle g\mid\xi\mid e\rangle\rvert=1.0\,\mathrm{nm}$ 기준 $\lvert M_{\mathrm{syn}}\rvert\simeq 28.9\,\mathrm{neV}$가 생긴다. 반면 컨베이어 EDSR에서 $A_x = 20\,\mathrm{nm}$를 쓰면 $20$배 작은 $b_\perp=0.025\,\mathrm{mT/nm}$로 똑같은 $f_R=7.0\,\mathrm{MHz}$를 얻으면서 국소 $\lvert M_{\mathrm{syn}}\rvert$을 $1.45\,\mathrm{neV}$로 $20$분의 $1$로 줄일 수 있다(5.5절 그림 5.6(a)에서 정량 비교한다). 다만 컨베이어는 긴 구간을 이동하므로 경로 도중 낮은 $E_{\mathrm{VS}}(X)$ 포켓이나 $E_Z\approx E_{\mathrm{VS}}$ 공명점을 스쳐 지나갈 위험을 12장 관점에서 별도로 점검해야 한다.

## 5.3 비단열 컨베이어 게이트 {#sec-diabatic-gate}

### 주파수 최솟값과 크게 기울어진 자기장 축

공명 컨베이어 EDSR은 $N_{\mathrm{rt}}$번의 왕복에 걸쳐 작은 회전을 차곡차곡 쌓는 방식이다. 반대로 **비단열 컨베이어 게이트(diabatic conveyor gate)**는 4.2절 예제 4.2의 원리를 직접 게이트로 활용해 단 한두 번의 이동과 끝점 대기만으로 고속 회전을 구현한다. [3]

외부 자기장과 미세자석의 표유 자기장이 서로 반대로 겹치는 특정 위치(예: QuTech 소자의 $x\approx 40\,\mathrm{nm}$ 부근)에서는 종방향 성분 $B_z(x)$가 크게 줄어 라모어 주파수가 최솟값(예: $f_L\approx 35\,\mathrm{MHz}$)을 찍고, 횡방향 성분 $B_x(x)$의 비중이 커지면서 총 자기장 축 $\hat{\mathbf n}(x)$이 $z$축에서 큰 각도 $\theta(x)$로 기울어진다(그림 5.3(a)). [3]

1. **빠른 전진(전하 단열, 스핀 비단열):** 전자를 기울어진 구간까지 빠르게 옮겨 스핀이 새 축 $\hat{\mathbf n}(\theta)$을 따라가지 못하게 만든다($\eta\sim 1$, 4.2절).
2. **끝점 대기 $t_w$:** 끝점에 정지해 시간 $t_w$ 동안 기다리면, 스핀 블로흐 벡터는 기울어진 새 축 $\hat{\mathbf n}(\theta)=(\sin\theta,0,\cos\theta)$ 둘레를 라모어 주파수 $f_L$로 세차 회전한다($\phi_w = 2\pi f_L t_w$).
3. **빠른 복귀 및 판독:** 출발점으로 빠르게 되돌려 $Z$ 기저로 판독한다.

**끝점 대기 진동 공식 유도.** 이상적 급변 이동으로 바닥 상태 $\lvert\downarrow\rangle$에서 출발해 끝점 축 $\hat{\mathbf n}(\theta)$ 둘레로 $\phi_w = 2\pi f_L t_w$만큼 회전하면, 오일러 전개 $R_{\hat{\mathbf n}}(\phi_w) = \cos\frac{\phi_w}{2}\,I - i\sin\frac{\phi_w}{2}\,(\sin\theta\,\sigma_x + \cos\theta\,\sigma_z)$에서 전이 진폭은 $\langle\uparrow\mid R_{\hat{\mathbf n}}(\phi_w)\mid\downarrow\rangle = -i\sin\frac{\phi_w}{2}\sin\theta$다. 따라서 제곱을 취하면 대기 시간 $t_w$에 따른 스핀 업 확률을 바로 얻는다(그림 5.3(b)).

$$
P_\uparrow(t_w)
= \sin^2\theta\,\sin^2(\pi f_L t_w)
= \frac{\sin^2\theta}{2}\bigl[1 - \cos(2\pi f_L t_w)\bigr].
$$

- **왜 4장의 $\sin^2(\theta/2)$($14.6\%$)가 아니라 $\sin^2\theta$($50\%$)인가?** 4장 그림 4.3(b)의 $\sin^2(\theta/2)$는 도착 직후 기울어진 축의 **순간 고유기저**로 투영한 비단열 여기 확률이다. 반면 5장의 식은 기울어진 축 둘레를 **반 바퀴($180^\circ$) 세차한 뒤 원래 출발점의 고정 $z$축 기저**로 복귀시켜 읽은 스핀 반전 확률이다. 남극 벡터가 $\theta=45^\circ$ 축에 대칭 반사되면 $2\theta=90^\circ$만큼 들려 적도면($P_\uparrow=\sin^2 45^\circ=50\%$)에 도달한다.
- **실제 실험과 6장(S13) 연결:** 실제 소자에서는 이동 속도가 유한해 통과 중 위상 오프셋 $\phi_0$이 더해지고, 판독 가시도 $V<1$ 때문에 관측 진폭이 $A=V\sin^2\theta$로 줄어든다. 즉 6.1절에서 다룰 S13 피팅식 $P_\downarrow(t_w) = P_{\mathrm{off}} + \frac{A}{2}[1-\cos(2\pi f_L t_w + \phi_0)]$로 바로 이어지며, 단일 대기 진동 진폭 $A$만으로는 $V$와 $\sin^2\theta$를 분리할 수 없다.

![**그림 5.3.** 비단열 컨베이어 게이트의 자기장 프로파일과 끝점 대기 진동(교육용 모형). (a) $x\approx 40\,\mathrm{nm}$ 부근에서 종성분이 줄어 $f_L=35\,\mathrm{MHz}$ 최솟값과 $\theta=45^\circ$ 축 기울기가 동시에 나타나는 프로파일. (b) $f_L=35\,\mathrm{MHz}$에서 기울기 각도 $\theta=30^\circ, 45^\circ, 60^\circ$에 따른 대기시간 진동 $P_\uparrow(t_w)$. $\theta=45^\circ$에서는 $t_\pi=14.3\,\mathrm{ns}$에 최대 $P_\uparrow=0.50$(적도면)에 도달한다.](figures/diabatic-gate-profile.png){#fig-diabatic-profile}

### $45^\circ$ 축의 Hadamard형 $\pi$ 회전과 다회 왕복 간섭

끝점의 자기장 축이 $z$축에서 정확히 $\theta=45^\circ$ 기울어져 있고($\hat{\mathbf n}_{45}=(\frac{1}{\sqrt 2},0,\frac{1}{\sqrt 2})$), 대기 시간 $t_\pi = 1/(2f_L)$ 동안 정확히 $\pi$ 회전하면 회전 연산자는 4.4절의 오일러 전개에 따라 다음과 같이 닫힌다.

$$
U = R_{\hat{\mathbf n}_{45}}(\pi)
= \exp\!\left(-i\frac{\pi}{2}\frac{\sigma_x+\sigma_z}{\sqrt 2}\right)
= -i\,\frac{\sigma_x + \sigma_z}{\sqrt 2}
= \frac{-i}{\sqrt 2}\begin{pmatrix} 1 & 1 \\ 1 & -1 \end{pmatrix}.
$$

물리적 스핀 기저 $(\lvert\uparrow\rangle,\lvert\downarrow\rangle)$의 행렬 모양은 전역 위상 $-i$를 제외하면 표준 **Hadamard 행렬**과 같다. 우리 교재의 논리 기저 대응($\lvert 0\rangle\equiv\lvert\downarrow\rangle$, $\lvert 1\rangle\equiv\lvert\uparrow\rangle$)으로 작용을 검산하면
$$
U\lvert 0\rangle = U\lvert\downarrow\rangle = +i\,\frac{\lvert 0\rangle - \lvert 1\rangle}{\sqrt 2} = +i\lvert -\rangle,\qquad
U\lvert 1\rangle = U\lvert\uparrow\rangle = -i\,\frac{\lvert 0\rangle + \lvert 1\rangle}{\sqrt 2} = -i\lvert +\rangle
$$
로, 논리 표준 Hadamard 게이트 $H=(\sigma_x-\sigma_z)/\sqrt 2$와 양쪽 가상 $Z(\pi)$ 기준 변환($U = i\,\sigma_z H \sigma_z$, 논리 $Z_{\mathrm{log}}=-\sigma_z$에서도 $Z_{\mathrm{log}} H Z_{\mathrm{log}} = \sigma_z H \sigma_z$)만큼만 다른 **Hadamard형 Clifford 게이트**다.

**예제 5.2. 단 한 번의 대기로는 $P_\uparrow=0.50$인데, 어떻게 완전한 스핀 반전(NOT)을 만드는가?** $\theta=45^\circ$, $f_L=35\,\mathrm{MHz}$에서 $t_\pi=1/(2\times 35\,\mathrm{MHz})\simeq 14.3\,\mathrm{ns}$ 동안 대기하면 남극의 $\lvert\downarrow\rangle$은 적도면의 $-x$축으로 옮겨 가 $P_\uparrow=0.50$에 그친다(그림 5.4(a) 청록색 궤적). 완전한 $\lvert\downarrow\rangle\to\lvert\uparrow\rangle$ 반전($X$ 게이트)을 만들려면 **출발점 복귀 후 $z$축 $\pi$ 세차($R_z(\pi)$)를 기다렸다가 같은 끝점으로 한 번 더 왕복해 $R_{\hat{\mathbf n}_{45}}(\pi)$를 다시 적용**하면 된다(**다회 왕복 간섭**, 그림 5.4(a)–(b)).
$$
R_{\hat{\mathbf n}_{45}}(\pi)\,R_z(\pi)\,R_{\hat{\mathbf n}_{45}}(\pi)
= \left(-i\frac{\sigma_x+\sigma_z}{\sqrt 2}\right)(-i\sigma_z)\left(-i\frac{\sigma_x+\sigma_z}{\sqrt 2}\right)
= +i\,\sigma_x ,
$$
즉 전역 위상 $+i$를 제외한 정확한 NOT($X$) 게이트가 되어 $P_\uparrow=1.00$에 도달한다($H Z H = X$ 항등식). 실제 소자에서는 순간 급변이 아니라 유한 속도 이동(**준단열/semi-diabatic 경로**)이므로 이동 구간 자체의 회전까지 합쳐 유효 회전축과 끝점·출발점 대기 시간을 조율한다. QuTech 원 연구는 이 비단열 컨베이어 게이트로 구성한 단일 큐비트 Clifford RB 충실도 $99.79\pm 0.01\%$를 보고했다(Fig. 3). [3]

![**그림 5.4.** 비단열 컨베이어 게이트의 블로흐 궤적과 두 컨베이어 게이트 펄스열 비교. (a) $\lvert\downarrow\rangle$에서 1회 왕복 $R_{45}(\pi)$는 적도면 $(-1,0,0)$에 도달하고(청록), 출발점 대기 $R_z(\pi)$(보라 점선) 뒤 2회째 $R_{45}(\pi)$(주황)를 거치면 북극 $\lvert\uparrow\rangle$로 완전히 반전된다. (b) 컨베이어 EDSR(다회 공명 사인 왕복)과 비단열 컨베이어 게이트(고속 이동 $+$ 끝점·출발점 대기)의 위치 펄스열 $X(t)$ 대조.](figures/diabatic-hadamard-bloch.png){#fig-diabatic-bloch}

## 5.4 이동 기반 두 큐비트 게이트 {#sec-transport-2q}

3.4절에서는 정지한 이중 양자점 사이의 배리어 전압으로 교환 결합 $J(t)$를 켜서 SWAP과 CPhase(CZ)를 구현했다. 선형 6점 소자(Q1–Q6)처럼 컨베이어 채널이 있으면, **이동하는 큐비트 Q2를 고정된 큐비트 Q5 옆까지 실어 날라 전자 파동함수를 겹치게 함으로써 교환 결합 $J(d)$를 켜는 이동 기반 2큐비트 게이트**를 만들 수 있다(그림 5.5(a)). [3] 이때 접근 속도(축 변화 속도), 최대 $J$와 $\lvert\Delta E_Z\rvert$의 비율, 대기 시간 $t_w$, 초기 상태에 따라 세 가지 물리 동작이 갈린다.

1. **느린 축 변화(단열 접근, $\lvert\Delta E_Z\rvert\gg J$) $\to$ 조건부 위상(CPhase):** Q2가 국소 자기장 축을 부드럽게 따라갈 수 있는 느린 속도로 Q5 근처까지 다가가 일정 시간 머문 뒤 돌아온다. 3.4절과 같이 flip-flop이 억제되고 유효 항 $\frac{J}{4}\sigma_{5z}\sigma_{2z}$($J>0$)에 의해 Q5 $=\lvert\downarrow\rangle_5$($\sigma_{5z}=-1$)일 때 Q2 세차 주파수가 $-J/(2h)$ 내려가고, Q5 $=\lvert\uparrow\rangle_5$($\sigma_{5z}=+1$)일 때 $+J/(2h)$ 올라가 조건부 위상 $\phi_{\mathrm{ent}}=\frac{1}{\hbar}\int J(t)\,dt$가 누적된다.
2. **빠른 축 변화(비단열 접근) $+$ 고정 대기 시간 $t_w$ $\to$ 제어 회전(Controlled Rotation, CR):** Q2를 자기장 축이 기울어진 Q5 인접 지점으로 빠르게(비단열적으로) 밀어 넣으면, Q2 스핀은 기울어진 축 주위로 세차하기 시작한다. 이때 Q5와의 교환 결합 $J>0$이 켜져 있으므로 Q2의 세차 주파수가 Q5 상태에 따라 $f_\downarrow < f_\uparrow$로 갈라진다(엄밀히는 Q2의 국소 자기장이 $\theta'$ 기울어져 있을 때 종방향 교환 $\frac{J}{4}\sigma_{5z}\sigma_{2z}$이 더해지면 두 가지의 유효 회전축 $\hat{\mathbf n}'_{\downarrow/\uparrow}$도 약간 달라지며 $J\ll h f_2$에서 주파수 차는 $\Delta f \approx (J/h)\cos\theta'$다. 아래 예제는 축 기울기 차이를 생략하고 주파수 동기화 원리만 분리한 최소 모형이다).
   - **단일 고정 대기 시간 $t_w$의 동기화 원리(그림 5.5(b)):** 양자 회로 실행 중에는 Q5가 중첩 상태일 수 있으므로 Q5 상태에 따라 대기 시간을 바꿀 수 없다. 대신 **단 하나의 고정된 대기 시간 $t_w$** 동안 한쪽은 정수 바퀴($n$바퀴, 복귀), 다른 쪽은 반정수 바퀴($m+\frac{1}{2}$바퀴, $\pi$ 회전)를 돌도록 맞춘다.
3. **큰 교환 결합($J\gg\lvert\Delta E_Z\rvert$) $+$ 반평행 준비 $\to$ SWAP형 인구수 진동:** Q2를 Q5에 더 바짝 접근시켜 $J$가 $\lvert\Delta E_Z\rvert$를 압도하게 만든 상태에서 두 스핀을 반평행($\lvert\uparrow\downarrow\rangle$ 또는 $\lvert\downarrow\uparrow\rangle$)으로 준비하면, 대기 시간에 따라 두 스핀이 점유율을 주고받는 SWAP형 진동이 나타난다(평행 $\lvert\uparrow\uparrow\rangle,\lvert\downarrow\downarrow\rangle$에서는 진동 없음).

![**그림 5.5.** 이동 기반 2큐비트 게이트의 세 영역과 제어 회전(CR) 동기화. (a) 이동하는 Q2가 고정된 Q5에 다가갈 때 거리 $d$에 따라 켜지는 교환 결합 $J(d)/h$와 세 동작 영역(Decoupled, CPhase/CR, SWAP)의 개념도. (b) 예제 5.3의 고정 대기 시간 동기화: $H_J=+\frac{J}{4}\sigma_{5z}\sigma_{2z}$($J/h=10\,\mathrm{MHz}$) 규약에서 $f_\downarrow=60\,\mathrm{MHz}$, $f_\uparrow=70\,\mathrm{MHz}$일 때 단 하나의 고정 시간 $t_w=50\,\mathrm{ns}$에 Q5 $=\lvert\downarrow\rangle$ 가지는 정확히 $3.0$바퀴(복귀), Q5 $=\lvert\uparrow\rangle$ 가지는 $3.5$바퀴($\pi$ 회전)를 마친다.](figures/transport-two-qubit.png){#fig-transport-2q}

**예제 5.3. 고정 대기 시간 $t_w=50\,\mathrm{ns}$ 제어 회전과 제어 큐비트 Q5의 가상 $Z$ 보정.** $H_J=+\frac{J}{4}\sigma_{5z}\sigma_{2z}$($J/h=10\,\mathrm{MHz}$) 모형에서, Q2가 Q5 옆의 기울어진 축 $\hat{\mathbf n}'$ 지점에 도착했을 때 Q5 $=\lvert\downarrow\rangle_5$($\lvert 0\rangle_5$)이면 Q2 세차 주파수가 $f_\downarrow=60\,\mathrm{MHz}$, Q5 $=\lvert\uparrow\rangle_5$($\lvert 1\rangle_5$)이면 $f_\uparrow=70\,\mathrm{MHz}$라 하자. 고정 대기 시간을 $t_w=50\,\mathrm{ns}$로 잡으면:
- Q5 $=\lvert\downarrow\rangle_5$ 가지: $60\,\mathrm{MHz}\times 50\,\mathrm{ns}=3.0$바퀴($\theta=6\pi$). 스핀 $1/2$에서 홀수 바퀴 회전은 $R_{\hat{\mathbf n}'}(6\pi)=\cos(3\pi)I=-I_2$다.
- Q5 $=\lvert\uparrow\rangle_5$ 가지: $70\,\mathrm{MHz}\times 50\,\mathrm{ns}=3.5$바퀴($\theta=7\pi$). $\sin(7\pi/2)=-1$이므로 회전 연산자는 $R_{\hat{\mathbf n}'}(7\pi)=-i\sin(7\pi/2)\,(\hat{\mathbf n}'\cdot\boldsymbol\sigma_2)=+iG_2$다($G_2\equiv\hat{\mathbf n}'\cdot\boldsymbol\sigma_2$).

Q5가 중첩 상태 $a\lvert\downarrow\rangle_5 + b\lvert\uparrow\rangle_5$이고 Q2가 임의의 상태 $\lvert\psi\rangle_2$라면 $50\,\mathrm{ns}$ 뒤 전체 상태는
$$
\bigl(-a\lvert\downarrow\rangle_5\bigr)\lvert\psi\rangle_2 + b\lvert\uparrow\rangle_5\bigl(+iG_2\lvert\psi\rangle_2\bigr)
= (-1)\Bigl[a\lvert\downarrow\rangle_5\lvert\psi\rangle_2 + (-ib)\lvert\uparrow\rangle_5\bigl(G_2\lvert\psi\rangle_2\bigr)\Bigr]
$$
가 된다. 전역 위상 $-1$을 묶고 나면 $\lvert\uparrow\rangle_5$ 가지에 $-i = e^{-i\pi/2}$의 상대위상이 남아 있다. 이 위상은 Q2 상태와 무관하게 **제어 큐비트 Q5의 두 가지 사이**에 붙은 것이므로, Q2가 아니라 **Q5에 가상 $Z$ 보정 $R_{5z}(-\pi/2)=\exp(+i\frac{\pi}{4}\sigma_{5z})$**를 적용해야 한다(검산: $\lvert\downarrow\rangle_5$에 $e^{-i\pi/4}$, $\lvert\uparrow\rangle_5$에 $(-i)e^{+i\pi/4}=e^{-i\pi/4}$가 곱해져 전역 위상 $e^{-i\pi/4}$만 남고 순수 제어 회전 $a\lvert\downarrow\rangle_5\lvert\psi\rangle_2 + b\lvert\uparrow\rangle_5 G_2\lvert\psi\rangle_2$가 완성된다).

**실험 해석의 엄격한 경계선.** 이동 기반 2큐비트 실험(QuTech Fig. 4 등)을 읽을 때는 **① 장치에서 실제로 측정된 진동과 동작**과 **② 그 해밀토니안 모형으로부터 접근 가능하다고 예측한 게이트 집합**을 섞지 말고 분명히 구분해야 한다. [3]

## 5.5 실습. 두 컨베이어 게이트의 펄스열과 관측 지표 구분하기 {#sec-conveyor-practice}

1부 실습 작업표에 따라, 컨베이어 EDSR과 비단열 컨베이어 게이트의 물리 원리·제어 손잡이·주요 신호·RB 수치를 한 표로 정리하고 **횡기울기 설계 트레이드오프**, **전하 이동 성공**, **스핀 상태 보존**, **논리 게이트 충실도**를 분리해 점검하자(그림 5.6).

| 비교 항목 | 공명 컨베이어 EDSR | 비단열 컨베이어 게이트 |
|:---|:---|:---|
| **구동 물리** | 횡기울기 $b_\perp$ 위 주기적 왕복으로 유효 AC 횡자기장 생성 | 축이 크게 기울어진 구간으로 고속 이동 후 새 축 둘레 세차 |
| **핵심 제어 손잡이** | 왕복 주기 $T_{\mathrm{rt}}$($=1/\bar f_L$), 왕복 거리, 왕복 횟수 $N_{\mathrm{rt}}$ | 끝점 위치, 이동 속도($\eta\sim 1$), 끝점·출발점 대기 시간 $t_w$ |
| **대표 관측 신호** | 왕복 횟수·주기 스윕의 Rabi chevron (예: $219\,\mathrm{nm}$, $\sim 120\,\mathrm{MHz}$) | 고정 끝점 대기시간 진동($\sim 40\,\mathrm{nm}, \sim 35\,\mathrm{MHz}$), 다회 왕복 간섭 |
| **원 연구 보고 RB** | 단일 큐비트 Clifford RB $99.84\pm 0.01\%$ [3] | 단일 큐비트 Clifford RB $99.79\pm 0.01\%$ [3] |

**예제 5.4. “두 $99\%$ 숫자가 이동(shuttling) 충실도인가?”** 그림 5.6(b)는 Clifford RB 충실도 $99.84\%$($r_C=0.16\%$, $p=0.9968$)와 $99.79\%$($r_C=0.21\%$, $p=0.9958$)에 대응하는 무작위 Clifford 시퀀스 감쇠 곡선이다. [3, 4] 이 두 숫자를 읽을 때 반드시 지켜야 할 구분선은 다음과 같다.

1. **Clifford RB 충실도 $\neq$ 단순 전하 운반 성공률:** 전자가 목적지 양자점에 잘 도착했는지는 전하 센서·펌핑 전류로 확인하는 별도 지표다.
2. **Clifford RB 충실도 $\neq$ 순수 위상 보존(운반) 충실도:** 2025년 단순 스핀 운반 실험 [5]과 컨베이어 이동을 **단일 큐비트 게이트의 제어 손잡이**로 쓴 Clifford RB 벤치마크 [3]는 서로 다른 측정 프로토콜과 목표 연산을 평가한다.
3. **단일 큐비트 Clifford RB $\neq$ 2큐비트 충실도:** 위 두 수치는 모두 단일 큐비트 Clifford 집합에 대한 평균 정확도이며, 특정 단일 게이트($X_{90}$) 정확도나 2큐비트 얽힘 충실도와 맞바꿔 부를 수 없다. [4, 6]

![**그림 5.6.** 횡기울기 $b_\perp$의 설계 트레이드오프와 단일 큐비트 Clifford RB 곡선. (a) 동일한 $f_R=7.0\,\mathrm{MHz}$($B_1=0.50\,\mathrm{mT}$)를 낼 때 정지 EDSR($b_\perp=0.50\,\mathrm{mT/nm}$) 대비 컨베이어 EDSR($b_\perp=0.025\,\mathrm{mT/nm}$)이 11.3절 합성 스핀–밸리 결합 $\lvert M_{\mathrm{syn}}\rvert$을 $20$배 낮추는 모습. (b) $F_C=99.84\%$와 $99.79\%$에 해당하는 단일 큐비트 Clifford RB 생존 곡선($A=0.45, B=0.50$ 교육용 예시).](figures/gate-metrics-tradeoff.png){#fig-gate-metrics}

다음 **6장**에서는 비단열 컨베이어 게이트의 끝점 대기시간 진동(S13–S14 공개 데이터)을 직접 피팅·보간하며 실측과 모델 추정의 경계를 가르고, 왕복 Ramsey와 Clifford RB, 그리고 표면 코드 패리티 측정으로 1부를 마무리한다.

~~~{=latex}
\Needspace{55mm}
~~~

## 이해 확인 (개념 점검)

1. **공간 주기와 시간 구동 주파수.** 정적인 주기적 횡자기장 $\mathbf B(X)=B_0\hat{\mathbf z}+B_1\cos(2\pi X/\Lambda)\hat{\mathbf x}$ 위를 전자가 등속 $v$로 달릴 때 유효 구동 주파수 $f_d$, 공명 속도 $v_{\mathrm{res}}$, 그리고 회전축($X$ 대 $Y$)은 각각 무엇이 정하는가? 이 과정이 2장의 정지 EDSR 해밀토니안과 왜 같은 형태를 갖는지 설명하라.
2. **컨베이어 EDSR의 공명 위치와 횡성분.** 컨베이어 EDSR에서 공명이 경로 평균 라모어 주파수 $\bar f_L$에서 나타난다는 사실만으로 스칼라 위상 모형이 검증되었다고 볼 수 있는가? 실제로 스핀을 뒤집는 자기장 성분은 무엇이며, 종방향 변조가 커지면 어떤 효과가 추가될 수 있는가?
3. **횡기울기 $b_\perp$의 설계 트레이드오프(11.3절 연결).** 정지 양자점 EDSR과 컨베이어 EDSR이 같은 라비 주파수 $f_R$을 만들 때, 컨베이어 EDSR이 더 작은 $b_\perp$를 쓸 수 있는 이유와 이것이 11.3절의 합성 스핀–밸리 결합 $M_{\mathrm{syn}}$에 미치는 영향을 설명하라.
4. **비단열 컨베이어 게이트의 $\sin^2\theta$ 한계와 다회 왕복.** 끝점 자기장 축이 $45^\circ$ 기울어져 있을 때, 4장의 순간 고유기저 여기 확률($\sin^2(\theta/2)=14.6\%$)과 5장의 복귀 후 스핀 반전 확률($\sin^2\theta=50\%$)이 왜 다른가? 또 두 번 왕복과 출발점 대기 $R_z(\pi)$로 완전 반전($100\%$)을 만드는 원리를 설명하라.
5. **이동 기반 2큐비트 게이트의 세 영역과 가상 $Z$ 대상.** Q2가 Q5에 접근할 때 CPhase, 제어 회전(CR), SWAP이 나타나는 조건을 비교하라. 또 예제 5.3의 CR에서 고정 대기 시간 $t_w$ 뒤 남은 상대위상을 보정하기 위해 가상 $Z$를 Q2가 아니라 **제어 큐비트 Q5**에 걸어야 하는 이유를 설명하라.
6. **두 $99\%$ RB 수치의 정확한 의미.** 컨베이어 EDSR($99.84\%$)과 비단열 컨베이어 게이트($99.79\%$)의 수치를 단순 전하 운반 성공률, 2025년 단순 스핀 운반 충실도, 특정 $X_{90}$ 충실도, 또는 2큐비트 충실도와 구별해야 하는 이유를 설명하라.

~~~{=latex}
\newpage
~~~

## 계산 연습 문제

**문제 1. 주기적 자기장 위 등속 공명 셔틀링.** 공간 주기 $\Lambda=250\,\mathrm{nm}$, 횡자기장 진폭 $B_1=0.40\,\mathrm{mT}$인 주기적 자기장 채널에서 라모어 주파수가 $f_L=80\,\mathrm{MHz}$인 실리콘 전자($g=2$)를 등속 이동시킨다. (a) 공명을 맞추기 위한 이동 속도 $v_{\mathrm{res}}$를 $\mathrm{m/s}$ 단위로 구하라. (b) 공명 라비 주파수 $f_R$, $\pi$ 펄스 시간 $t_\pi$, 그리고 $\pi$ 회전에 필요한 이동 거리 $L_\pi$($\mathrm{nm}$ 및 $\Lambda$ 배수)를 구하라.

**문제 2. 공명 컨베이어 EDSR의 왕복 횟수 계산.** 평균 라모어 주파수가 $\bar f_L=120\,\mathrm{MHz}$인 구간에서 횡방향 자기장 기울기가 $b_\perp=0.030\,\mathrm{mT/nm}$이다. 컨베이어로 전자를 진폭 $A_x=15\,\mathrm{nm}$(왕복 폭 $30\,\mathrm{nm}$)로 공명 왕복시킬 때, (a) 유효 횡자기장 진폭 $B_1$과 공명 라비 주파수 $f_R$을 구하라. (b) 공명 $\pi$ 회전에 걸리는 시간 $t_\pi$와 필요한 왕복 횟수 $N_{\mathrm{rt}}$를 구하라.

**문제 3. 비단열 컨베이어 게이트의 대기 시간과 기울기 각도 한계.** 끝점의 라모어 주파수가 $f_L=40\,\mathrm{MHz}$인 비단열 컨베이어 게이트에서 바닥 상태 $\lvert\downarrow\rangle$로 급변 도착했다. (a) 끝점 축 기울기가 $\theta=45^\circ$일 때 첫 최대 반전에 걸리는 대기 시간 $t_\pi$와 그때의 $P_\uparrow$를 구하라. (b) 만약 소자 설계상 축 기울기가 $\theta=30^\circ$에 그쳤다면 1회 대기로 도달할 수 있는 최대 $P_\uparrow$는 얼마인가? (c) $\theta=45^\circ$에서 출발점 $R_z(\pi)$를 끼워 2회 왕복하면 최종 $P_\uparrow$가 얼마가 되는지 확인하라.

**문제 4. $45^\circ$ 축 $\pi$ 회전의 행렬 검산과 논리 Hadamard 비교.** 물리 스핀 기저 $(\lvert\uparrow\rangle,\lvert\downarrow\rangle)$에서 $U = R_{\hat{\mathbf n}_{45}}(\pi) = -i(\sigma_x+\sigma_z)/\sqrt 2$라 하자. (a) $U^2 = -I$임을 행렬 곱셈으로 확인하라. (b) 우리 교재의 논리 기저 $\lvert 0\rangle\equiv\lvert\downarrow\rangle=(0,1)^{\mathsf T}$, $\lvert 1\rangle\equiv\lvert\uparrow\rangle=(1,0)^{\mathsf T}$에 $U$를 작용시켜 $U\lvert 0\rangle$과 $U\lvert 1\rangle$을 구하고, 논리 표준 Hadamard $H=(\sigma_x-\sigma_z)/\sqrt 2$와의 관계($U = i\,\sigma_z H \sigma_z$)를 확인하라.

**문제 5. 이동 기반 제어 회전(CR)의 고정 대기 시간 동기화.** $H_J=+\frac{J}{4}\sigma_{5z}\sigma_{2z}$($J/h=8.0\,\mathrm{MHz}$) 모형에서, 이동하는 Q2가 Q5 옆의 기울어진 축 $\hat{\mathbf n}'$에 도착했을 때 Q5 $=\lvert\downarrow\rangle_5$이면 Q2 세차 주파수가 $f_\downarrow=32\,\mathrm{MHz}$, Q5 $=\lvert\uparrow\rangle_5$이면 $f_\uparrow=40\,\mathrm{MHz}$다. (a) 단 하나의 고정 대기 시간 $t_w$ 동안 Q5 $=\lvert\downarrow\rangle_5$ 가지는 정수 바퀴, Q5 $=\lvert\uparrow\rangle_5$ 가지는 반정수 바퀴를 돌게 되는 가장 짧은 $t_w$를 구하고 각 가지의 회전 바퀴 수를 확인하라. (b) 이때 두 가지의 스핀 $1/2$ 회전 연산자($R(2n\pi)$ 대 $R((2m+1)\pi)$)를 쓰고(예제 5.3의 홀수 바퀴와 비교하라), Q5 중첩 상태의 상대위상을 맞추기 위해 어느 큐비트에 어떤 각도의 가상 $Z$ 보정을 걸어야 하는지 구하라.

**문제 6. 횡기울기 $b_\perp$와 합성 스핀–밸리 결합 $\lvert M_{\mathrm{syn}}\rvert$ 비교(11.3절 연결).** 동일한 공명 라비 주파수 $f_R=7.0\,\mathrm{MHz}$($B_1=0.50\,\mathrm{mT}$)를 얻기 위해, 정지 EDSR은 $b_\perp=0.50\,\mathrm{mT/nm}, A_x=1.0\,\mathrm{nm}$를, 컨베이어 EDSR은 $b_\perp=0.025\,\mathrm{mT/nm}, A_x=20\,\mathrm{nm}$를 사용한다. 밸리 간 위치 행렬원소가 $\lvert\langle g\mid\xi\mid e\rangle\rvert=1.0\,\mathrm{nm}$일 때, 두 방식의 합성 스핀–밸리 결합 $\lvert M_{\mathrm{syn}}\rvert = \frac{g\mu_B}{2}\lvert b_\perp\langle g\mid\xi\mid e\rangle\rvert$($g=2$)을 $\mathrm{neV}$ 단위로 각각 계산하고 비교하라.

**문제 7. 컨베이어 게이트 Clifford RB 감쇠율 환산.** 원 연구에서 보고된 단일 큐비트 Clifford RB 충실도는 컨베이어 EDSR이 $99.84\%$, 비단열 컨베이어 게이트가 $99.79\%$다. (a) 단일 큐비트($d=2$) 공식 $r_C=(1-p)/2$를 이용해 두 방식의 Clifford당 오차율 $r_C$와 감쇠 매개변수 $p$를 각각 구하라. (b) SPAM 계수가 $A=0.45, B=0.50$으로 동일할 때, 무작위 Clifford $m=100$개 실행 후 생존 확률 $P(100)$을 각각 계산하라.

## 이해 확인 해설

**1번 해설.**
- **유효 구동 주파수, 공명 속도, 회전축:** 전자가 $X(t)=X_0+vt$로 이동하면 정적 횡자기장 $B_1\cos(2\pi X/\Lambda)$가 시간 의존 교류 횡자기장 $B_1\cos(2\pi f_d t+\phi_0)$로 변환되며, 유효 구동 주파수는 $f_d = v/\Lambda$다. 이 값이 $f_L$과 일치하는 $v_{\mathrm{res}} = f_L\Lambda$에서 공명 회전이 일어나고, 진입 시점(파형 시작 위상 $\phi_0$)이 라모어 시계에 대해 갖는 위상차가 회전축($X$ 대 $Y$)을 정한다.
- **2장 EDSR과의 등가성:** 스핀 입장에서 정적 종자기장 $B_0\hat{\mathbf z}$와 직교하는 진동 횡자기장 $B_1\cos(\omega_d t+\phi_0)\hat{\mathbf x}$가 걸린 해밀토니안 $H_{\mathrm{lab}}=\frac{\hbar\omega_L}{2}\sigma_z+\hbar\Omega\cos(\omega_d t+\phi_0)\sigma_x$는 2.3절 정지 EDSR과 동일하므로 회전 좌표계와 RWA·라비 공식이 그대로 적용된다.

**2번 해설.**
- **스칼라 모형 미검증과 횡성분:** 경로 평균 라모어 주파수 $\bar f_L$이 공명 중심 위치를 설명하는 것은 종방향 제만 크기의 시간 평균을 반영한 결과일 뿐이며, 전체 스핀 회전 동역학이 스칼라 모형으로 검증되었다는 뜻이 아니다. 스핀을 $\lvert\downarrow\rangle$과 $\lvert\uparrow\rangle$ 사이에서 실제로 뒤집는 원천은 국소 축에 수직인 **횡방향 자기장 변조 $B_\perp[X(t)]$**다.
- **큰 종방향 변조의 효과:** 왕복 폭이 넓어져 종방향 자기장 변조($b_\parallel A_x$)가 $f_{\mathrm{rt}}$에 견줄 만큼 커지면, 주파수 변조(FM) 효과로 유효 라비 진폭이 재규격화되고 고조파 공명($n f_{\mathrm{rt}}\approx\bar f_L$)이 추가로 열릴 수 있다.

**3번 해설.**
- **더 작은 $b_\perp$ 가능 이유:** 유효 교류 진폭이 $B_1 = \lvert b_\perp\rvert A_x$이므로, 정지 양자점($A_x\sim 1\,\mathrm{nm}$)보다 $10\text{--}100$배 넓은 왕복 진폭 $A_x$를 쓰는 컨베이어 EDSR에서는 그 비율만큼 더 완만한 횡기울기 $b_\perp$로도 똑같은 라비 주파수 $f_R$을 얻을 수 있다.
- **11.3절 합성 SOC 영향:** 11.3절의 합성 스핀–밸리 결합 $\lvert M_{\mathrm{syn}}\rvert = \frac{g\mu_B}{2}\lvert b_\perp\langle g\mid\xi\mid e\rangle\rvert$은 $b_\perp$에 비례하므로, 같은 $f_R$ 조건에서 컨베이어 EDSR은 국소 $\lvert M_{\mathrm{syn}}\rvert$을 크게 낮출 수 있다. 다만 이동 구간이 길어지므로 경로 전체의 저간격 $E_{\mathrm{VS}}$ 포켓과 스핀–밸리 공명점을 별도로 관리해야 한다.

**4번 해설.**
- **$\sin^2(\theta/2)$ 대 $\sin^2\theta$의 차이:** 4장의 $\sin^2(\theta/2)=14.6\%$는 도착 직후 기울어진 축의 **순간 고유기저**로 투영한 비단열 여기 확률이다. 반면 5장의 $\sin^2\theta=50\%$는 그 $45^\circ$ 축 둘레를 반 바퀴($180^\circ$) 세차한 뒤 원래 출발점의 **고정 $z$축 기저**로 복귀시켜 읽은 스핀 반전 확률이다(남극이 $45^\circ$ 축에 대칭 반사되면 $2\theta=90^\circ$만큼 들려 적도면에 도달한다).
- **다회 왕복 간섭:** 1회 왕복으로 적도면 $-x$축에 옮겨 둔 스핀을 출발점에서 $R_z(\pi)$만큼 돌려 $+x$축으로 옮긴 뒤, 다시 $45^\circ$ 축에서 $\pi$ 회전시키면 $+x$축이 $45^\circ$ 축에 대칭 반사되어 정확히 북극 $\lvert\uparrow\rangle$($P_\uparrow=1.0$)에 도달한다($R_{45}(\pi)R_z(\pi)R_{45}(\pi)=+i\sigma_x$).

**5번 해설.**
- **세 영역 비교:** Q2가 Q5에 다가갈 때 ① 느린 축 변화(단열 접근) + $\lvert\Delta E_Z\rvert\gg J$에서는 점유율 변화 없이 조건부 위상만 쌓이는 **CPhase**, ② 빠른 축 변화(비단열 접근) + 기울어진 축에서의 고정 대기 $t_w$ 동기화에서는 Q5 상태에 따라 Q2가 회전하거나 복귀하는 **제어 회전(CR)**, ③ $J\gg\lvert\Delta E_Z\rvert$까지 바짝 접근 + 반평행 준비에서는 두 스핀 점유율이 맞바뀌는 **SWAP 진동**이 나타난다.
- **Q5에 가상 $Z$를 거는 이유:** $50\,\mathrm{ns}$ 뒤 생기는 상대위상 $-i$는 Q2 내부 상태($\lvert\downarrow\rangle_2,\lvert\uparrow\rangle_2$) 사이가 아니라 **Q5의 $\lvert\downarrow\rangle_5$ 가지와 $\lvert\uparrow\rangle_5$ 가지 사이**에 붙어 있다. Q2에 $Z$를 걸면 Q2 상태만 망가지고 가지 간 위상은 사라지지 않으므로, 반드시 제어 큐비트 Q5에 $R_{5z}(-\pi/2)$를 걸어야 한다.

**6번 해설.**
- $99.84\%$와 $99.79\%$는 모두 이동을 제어 손잡이로 구현한 **단일 큐비트 Clifford 게이트 집합의 평균 RB 충실도**다. 이는 전자가 목적지에 도착하는 **전하 운반 성공률**, 2025년 단순 장거리 셔틀링 중 중첩 위상을 유지하는 **운반 충실도**, 개별 $X_{90}$ 펄스 충실도(교차 RB 필요), 그리고 **2큐비트 게이트 충실도**와 측정 프로토콜·오류 채널이 모두 다르므로 서로 바꿔 부를 수 없다.

~~~{=latex}
\newpage
~~~

## 계산 연습 문제 풀이

**문제 1 풀이.**
(a) 공명 조건 $f_d = v_{\mathrm{res}}/\Lambda = f_L$에서
$$
v_{\mathrm{res}} = f_L\Lambda = (80\times 10^{-3}\,\mathrm{ns}^{-1})(250\,\mathrm{nm}) = 20.0\,\mathrm{nm/ns}\;(20.0\,\mathrm{m/s}).
$$
(b) $g=2$에서 $g\mu_B/h \simeq 27.99\,\mathrm{GHz/T}$이므로
$$
f_R = \frac{g\mu_B B_1}{2h} = \frac{27.99\,\mathrm{GHz/T}\times 0.40\times 10^{-3}\,\mathrm T}{2} \simeq 5.60\,\mathrm{MHz},
$$
$$
t_\pi = \frac{1}{2f_R} = \frac{1}{2\times 5.60\times 10^{-3}\,\mathrm{ns}^{-1}} \simeq 89.3\,\mathrm{ns},
\qquad
L_\pi = v_{\mathrm{res}} t_\pi = (20.0\,\mathrm{nm/ns})(89.3\,\mathrm{ns}) \simeq 1786\,\mathrm{nm}\;(7.14\,\Lambda).
$$

**문제 2 풀이.**
(a) 유효 횡자기장 진폭은 $B_1 = \lvert b_\perp\rvert A_x = (0.030\,\mathrm{mT/nm})(15\,\mathrm{nm}) = 0.45\,\mathrm{mT}$다. 공명 라비 주파수는
$$
f_R = \frac{g\mu_B B_1}{2h} \simeq \frac{27.99\,\mathrm{GHz/T}\times 0.45\times 10^{-3}\,\mathrm T}{2} \simeq 6.30\,\mathrm{MHz}.
$$
(b) $\pi$ 펄스 시간은 $t_\pi = 1/(2f_R) \simeq 79.4\,\mathrm{ns}$다. 공명 왕복 주기 $T_{\mathrm{rt}} = 1/\bar f_L = 1/(0.120\,\mathrm{ns}^{-1}) \simeq 8.33\,\mathrm{ns}$이므로 필요한 왕복 횟수는
$$
N_{\mathrm{rt}} = \frac{t_\pi}{T_{\mathrm{rt}}} = \bar f_L t_\pi = (0.120\,\mathrm{ns}^{-1})(79.4\,\mathrm{ns}) \simeq 9.53
$$
회다.

**문제 3 풀이.**
(a) 반 주기 대기 시간은 $t_\pi = 1/(2f_L) = 1/(2\times 0.040\,\mathrm{ns}^{-1}) = 12.5\,\mathrm{ns}$이고, 그때의 최대 업 확률은 $P_\uparrow(t_\pi) = \sin^2 45^\circ = 0.50$($50\%$)다.
(b) $\theta=30^\circ$이면 1회 대기로 도달할 수 있는 최대 업 확률은 $P_{\uparrow,\max} = \sin^2 30^\circ = 0.25$($25\%$)로, 한 번의 대기로는 적도면($0.50$)에도 닿지 못한다.
(c) $\theta=45^\circ$에서 $R_{45}(\pi)R_z(\pi)R_{45}(\pi) = +i\sigma_x$이므로 $\lvert\downarrow\rangle$이 $+i\lvert\uparrow\rangle$로 완전히 반전되어 $P_\uparrow = 1.00$($100\%$)이 된다.

**문제 4 풀이.**
(a) $\sigma_x^2 = \sigma_z^2 = I$이고 $\sigma_x\sigma_z + \sigma_z\sigma_x = 0$(반교환)이므로
$$
U^2 = (-i)^2\,\frac{(\sigma_x+\sigma_z)^2}{2}
= (-1)\,\frac{\sigma_x^2 + \sigma_x\sigma_z + \sigma_z\sigma_x + \sigma_z^2}{2}
= -\frac{2I}{2} = -I .
$$
(b) 행렬 $U = \frac{-i}{\sqrt 2}\begin{pmatrix}1 & 1\\ 1 & -1\end{pmatrix}$을 $\lvert 0\rangle=(0,1)^{\mathsf T}$, $\lvert 1\rangle=(1,0)^{\mathsf T}$에 곱하면
$$
U\lvert 0\rangle = \frac{-i}{\sqrt 2}\begin{pmatrix}1\\ -1\end{pmatrix} = +i\,\frac{\lvert 0\rangle-\lvert 1\rangle}{\sqrt 2} = +i\lvert -\rangle,\qquad
U\lvert 1\rangle = \frac{-i}{\sqrt 2}\begin{pmatrix}1\\ 1\end{pmatrix} = -i\,\frac{\lvert 0\rangle+\lvert 1\rangle}{\sqrt 2} = -i\lvert +\rangle.
$$
논리 표준 Hadamard는 $\lvert 0\rangle\mapsto\lvert +\rangle$, $\lvert 1\rangle\mapsto\lvert -\rangle$, 즉 물리 기저 $(\lvert 1\rangle,\lvert 0\rangle)$에서 $H=\frac{1}{\sqrt 2}\begin{pmatrix}-1 & 1\\ 1 & 1\end{pmatrix}=\frac{\sigma_x-\sigma_z}{\sqrt 2}$다. 양옆에 $\sigma_z$를 곱하면 $\sigma_z H\sigma_z = \frac{-\sigma_x-\sigma_z}{\sqrt 2}$이므로 $i\,\sigma_z H\sigma_z = -i\frac{\sigma_x+\sigma_z}{\sqrt 2} = U$가 성립한다.

**문제 5 풀이.**
(a) 두 주파수 차이가 $J/h = f_\uparrow - f_\downarrow = 8.0\,\mathrm{MHz}$이므로 위상 차가 $\pi$($0.5$바퀴)가 되는 최소 시간은
$$
t_w = \frac{0.5}{8.0\times 10^{-3}\,\mathrm{ns}^{-1}} = 62.5\,\mathrm{ns}.
$$
검산하면 Q5 $=\lvert\downarrow\rangle_5$ 가지는 $32\,\mathrm{MHz}\times 62.5\,\mathrm{ns} = 2.0$바퀴(짝수 정수), Q5 $=\lvert\uparrow\rangle_5$ 가지는 $40\,\mathrm{MHz}\times 62.5\,\mathrm{ns} = 2.5$바퀴(반정수)로 두 조건을 동시에 만족한다.
(b) Q5 $=\lvert\downarrow\rangle_5$ 가지는 짝수 바퀴($\theta=4\pi$)이므로 예제 5.3의 홀수 바퀴($-I_2$)와 달리 부호 반전 없이 $R_{\hat{\mathbf n}'}(4\pi)=+I_2$다. Q5 $=\lvert\uparrow\rangle_5$ 가지는 $2.5$바퀴($\theta=5\pi$)이므로 $R_{\hat{\mathbf n}'}(5\pi)=-iG_2$다. 전체 상태가 $a\lvert\downarrow\rangle_5\lvert\psi\rangle_2 + (-ib)\lvert\uparrow\rangle_5(G_2\lvert\psi\rangle_2)$이므로, 예제 5.3과 똑같이 **제어 큐비트 Q5에 가상 $Z$ 보정 $R_{5z}(-\pi/2)$**를 걸면 두 가지 위상이 $e^{-i\pi/4}$로 일치한다.

**문제 6 풀이.**
$g=2$에서 $\frac{g\mu_B}{2} = \mu_B \simeq 57.88\,\mu\mathrm{eV/T} = 57.88\,\mathrm{neV/mT}$다.
- **정지 EDSR ($b_\perp=0.50\,\mathrm{mT/nm}$):**
$$
\lvert M_{\mathrm{syn}}\rvert_{\mathrm{stat}}
= (57.88\,\mathrm{neV/mT})(0.50\,\mathrm{mT/nm})(1.0\,\mathrm{nm}) \simeq 28.9\,\mathrm{neV}.
$$
- **컨베이어 EDSR ($b_\perp=0.025\,\mathrm{mT/nm}$):**
$$
\lvert M_{\mathrm{syn}}\rvert_{\mathrm{conv}}
= (57.88\,\mathrm{neV/mT})(0.025\,\mathrm{mT/nm})(1.0\,\mathrm{nm}) \simeq 1.45\,\mathrm{neV}.
$$
동일한 라비 주파수 $f_R=7.0\,\mathrm{MHz}$를 얻으면서도, $20$배 넓은 왕복 진폭($A_x=20\,\mathrm{nm}$)을 쓰는 컨베이어 EDSR이 국소 합성 스핀–밸리 결합 $\lvert M_{\mathrm{syn}}\rvert$을 $20$분의 $1$로 줄인다.

**문제 7 풀이.**
(a) $r_C = 1 - F_C$, $p = 1 - 2r_C$를 적용한다.
- **컨베이어 EDSR ($F_C=99.84\%$):** $r_C = 0.0016$ ($0.16\%$), $p = 1 - 0.0032 = 0.9968$.
- **비단열 컨베이어 게이트 ($F_C=99.79\%$):** $r_C = 0.0021$ ($0.21\%$), $p = 1 - 0.0042 = 0.9958$.
(b) $m=100$에서 $P(100) = 0.50 + 0.45\,p^{100}$을 계산하면:
- **컨베이어 EDSR:** $p^{100} = (0.9968)^{100} \simeq 0.7258 \implies P(100) \simeq 0.50 + 0.45(0.7258) \simeq 0.827$.
- **비단열 컨베이어 게이트:** $p^{100} = (0.9958)^{100} \simeq 0.6565 \implies P(100) \simeq 0.50 + 0.45(0.6565) \simeq 0.795$.

~~~{=latex}
\Needspace{58mm}
~~~

## 참고문헌

1. M. Pioro-Ladrière et al., “Electrically driven single-electron spin resonance in a slanting Zeeman field,” *Nat. Phys.* **4**, 776–779 (2008). [DOI](https://doi.org/10.1038/nphys1053)
2. V. Langrock et al., “Blueprint of a scalable spin qubit shuttle device for coherent mid-range qubit transfer in disordered Si/SiGe/SiO$_2$,” *PRX Quantum* **4**, 020305 (2023). [DOI](https://doi.org/10.1103/PRXQuantum.4.020305)
3. M. De Smet, Y. Matsumoto et al., “Spin qubit operations by conveyor-mode shuttling,” *arXiv:2606.21452* (2026). [arXiv](https://arxiv.org/abs/2606.21452)
4. E. Magesan, J. M. Gambetta, and J. Emerson, “Scalable and robust randomized benchmarking of quantum processes,” *Phys. Rev. Lett.* **106**, 180504 (2011). [DOI](https://doi.org/10.1103/PhysRevLett.106.180504)
5. M. De Smet, Y. Matsumoto et al., “High-fidelity single-spin shuttling in silicon,” *Nat. Nanotechnol.* **20**, 866–872 (2025). [DOI](https://doi.org/10.1038/s41565-025-01920-5)
6. G. Burkard et al., “Semiconductor spin qubits,” *Rev. Mod. Phys.* **95**, 025003 (2023). [DOI](https://doi.org/10.1103/RevModPhys.95.025003)
