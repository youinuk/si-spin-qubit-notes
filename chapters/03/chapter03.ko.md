---
title: "Ramsey 간섭·결맞음·교환 결합"
lang: ko-KR
footer: "실리콘 양자점과 스핀 큐비트 / 1부 3장"
---

# 3장. Ramsey 간섭·결맞음·교환 결합

2장에서는 단일 스핀을 준비하고, 마이크로파 펄스로 돌리고, 전하 신호로 판독하는 전 과정을 살펴보았다. 그런데 스핀 큐비트의 양자 정보는 $|\downarrow\rangle$과 $|\uparrow\rangle$의 점유 확률에만 들어 있지 않다. 두 상태 사이의 **상대위상(relative phase)**이 중첩의 방향을 결정하며, $Z$ 기저 판독만으로는 이 위상이 드러나지 않는다.

이 장에서는 먼저 **Ramsey 간섭계**로 상대위상을 점유율 차이로 변환해 읽는 법과, 물리적 $Z$ 회전 및 **가상 $Z$ 보정(virtual-$Z$ gate)**의 차이를 익힌다. 이어서 환경 잡음이 위상을 흐리게 하는 시간 척도($T_1, T_2^*, T_2^{\mathrm{Hahn}}$)와 **무작위 벤치마킹(RB)**으로 게이트 정확도를 분리해 재는 원리를 정리한다. 후반부에서는 2전자 **Fermi–Hubbard 모형**에서 출발해 교환 결합 $J(\varepsilon_2)$의 미시적 기원인 운동 교환을 유도하고, 이를 바탕으로 **SWAP**과 **조건부 위상(CPhase/CZ)** 게이트를 구현해 Bell 상태 $|\Phi^+\rangle$를 만들고 검증하는 실습으로 마무리한다. 기호는 1–2장과 같이 $|0\rangle=|\downarrow\rangle$, $|1\rangle=|\uparrow\rangle$, 스핀 파울리 행렬 $\sigma_i$, 두 전자 디튜닝 $\varepsilon_2=E(1,1)-E(0,2)$를 유지한다.

## 3.1 Ramsey 간섭계와 물리적·가상 $Z$ 회전 {#sec-ramsey}

### 왜 $Z$ 기저 판독만으로는 상대위상이 보이지 않는가

임의의 단일 스핀 순수 상태를 기저 $(|\uparrow\rangle,|\downarrow\rangle)$로 쓰면 다음과 같다.

$$
|\psi\rangle = \alpha|\uparrow\rangle + \beta e^{i\phi}|\downarrow\rangle,
\qquad
|\alpha|^2 + |\beta|^2 = 1.
$$

$Z$ 기저 측정은 $|\uparrow\rangle$과 $|\downarrow\rangle$의 점유 확률 $P_\uparrow = |\langle\uparrow|\psi\rangle|^2 = |\alpha|^2$, $P_\downarrow = |\beta|^2$만 돌려주므로 상대위상 $\phi$는 완전히 사라진다. 예를 들어 $+x$ 상태 $(|\uparrow\rangle+|\downarrow\rangle)/\sqrt2$와 $+y$ 상태 $(|\uparrow\rangle+i|\downarrow\rangle)/\sqrt2$는 $Z$ 기저에서 모두 업·다운이 $50\%$씩 나온다. 상대위상을 읽으려면 판독 직전에 두 성분을 다시 간섭시켜 **적도면의 위상 차이를 $Z$축 점유율 차이로 변환**해야 한다.

### 실제 단일 스핀 게이트와 Ramsey 5단계

2.3절에서 보았듯, ESR이나 미세자석 EDSR에서 회전축을 $x$에서 $y$로 바꾸는 손잡이는 전자기파의 공간 편광 방향이 아니다. 실험실의 교류 자기장(또는 게이트 전기장에 의한 위치 진동)은 $z$축에 수직인 고정된 한 방향으로 진동하며, **같은 게이트에 인가하는 마이크로파 파형의 시간 위상 $\phi_{\mathrm{mw}}$**만 $90^\circ$($1/4$주기) 앞당기거나 늦춰 회전 좌표계의 가로축을 정한다. 펄스 길이 $t_p$가 회전각 $\theta=\Omega t_p$를 정하고, 기준 발진기(local oscillator, 주파수 $f_{\mathrm{LO}}$)에 대한 파형 위상 $\phi_{\mathrm{mw}}$가 회전축 방향을 정한다.

Ramsey 간섭계는 라비 진동으로 $\pi/2$ 펄스 길이($t_{\pi/2}=1/(4f_R)$)를 보정한 뒤, 두 $\pi/2$ 펄스 사이에 구동 없는 자유 진화 시간 $\tau$를 끼워 넣는 5단계 절차다(그림 3.1).

1. **초기화:** 바닥 스핀 상태 $|0\rangle=|\downarrow\rangle$(물리적 스핀 블로흐 구의 남극 $(0,0,-1)$)을 준비한다.
2. **첫 번째 $\pi/2$ 펄스:** $R_y(-\pi/2)=\exp(+i\frac{\pi}{4}\sigma_y)$를 가해 남극의 스핀을 적도면의 $+x$축 $(1,0,0)$으로 눕혀 균등 중첩 $(|\uparrow\rangle+|\downarrow\rangle)/\sqrt2$을 만든다.
3. **자유 진화(대기 시간 $\tau$):** 마이크로파 구동을 끈 채 기다린다. 기준 발진기와 함께 도는 회전 좌표계에서는 정적 자기장 $H_Z=(E_Z/2)\sigma_z$와 기준 회전의 차이인 유효 디튜닝 $\Delta f = f_L - f_{\mathrm{LO}}$($\delta = 2\pi\Delta f$)만큼 적도면 위에서 상대위상 $\phi = \delta\tau = 2\pi(f_L - f_{\mathrm{LO}})\tau$가 누적되어 블로흐 벡터가 $(\cos\phi,\sin\phi,0)$으로 돌아간다.
4. **분석 $\pi/2$ 펄스(분석 위상 $\alpha$):** 적도면의 기준 방향 $(\cos\alpha,\sin\alpha,0)$ 성분을 $Z$축으로 들어 올려 내적 $\cos(\phi-\alpha)$을 점유율로 읽을 수 있게 만든다(우리 규약 $|0\rangle=|\downarrow\rangle$에서는 축 각도 $\alpha+\pi/2$ 둘레의 $+\pi/2$ 회전, 즉 $\alpha=0,\pi/2,\pi,3\pi/2$에 대해 차례로 $+Y_{\pi/2}, -X_{\pi/2}, -Y_{\pi/2}, +X_{\pi/2}$ 펄스가 해당한다).
5. **$Z$ 기저 판독:** 최종 점유 확률 $p(\alpha)$를 측정한다.

![**그림 3.1.** Ramsey 간섭계의 5단계 절차와 직교 위상 추출. (a) 준비 → 첫 $\pi/2$ 펄스 → 자유 진화 $\tau$ → 분석 위상 $\alpha$의 두 번째 $\pi/2$ 펄스 → $Z$ 기저 판독. (b) 블로흐 구 적도면에서 누적 위상 $\phi=\pi/4$와 네 분석 방향 $\alpha\in\{0,\pi/2,\pi,3\pi/2\}$의 투영 관계. $C$와 $S$가 각각 코사인·사인 성분을 분리한다.](figures/ramsey-sequence.png){#fig-ramsey-seq}

### 네 분석 위상($\alpha=0,\pi/2,\pi,3\pi/2$)과 $2\pi$ 감김

위 교육용 위상 규약에서 진동 중심을 $p_{\mathrm{off}}$(이상적 값 $1/2$), 진폭을 $A$(이상적 값 $1/2$, 대비 $V = p_{\max}-p_{\min} = 2A$)라 두면 측정 확률은 다음과 같다.

$$
p(\alpha) = p_{\mathrm{off}} + A\cos(\phi - \alpha).
$$

마주 보는 분석 위상 쌍의 차이를 취하면 두 직교 성분(quadrature) $C$와 $S$를 얻는다.

$$
C = p(0) - p(\pi) = 2A\cos\phi,\qquad
S = p(\pi/2) - p(3\pi/2) = 2A\sin\phi,
$$

$$
\hat\phi = \operatorname{atan2}(S, C)\pmod{2\pi}.
$$

**왜 분석 위상을 네 개나 쓰는가?** 첫째, 마주 보는 쌍 $p(0)-p(\pi)$와 $p(\pi/2)-p(3\pi/2)$를 빼면 실험마다 달라지는 미지의 중심선 $p_{\mathrm{off}}$가 정확히 소거된다. 둘째, 두 성분의 비 $\operatorname{atan2}(S,C)$를 취하면 판독 대비에 해당하는 진폭 $2A$까지 소거되고 부호 조합으로 사분면이 유일하게 결정된다. 다만 결과는 어디까지나 **$2\pi$를 법으로 한 감긴 위상(wrapped phase)**이다. $\phi$와 $\phi+2\pi n$($n\in\mathbb Z$)은 네 확률이 완전히 같으므로, 단일 대기 시간의 Ramsey 측정만으로는 몇 바퀴 돌았는지 알 수 없다(6장·Paper 1에서 다루는 위상 풀기 난제의 출발점이다).

**실제 실험의 규약과 기준 발진기 주의사항.** 위 식의 $+$ 부호는 첫 펄스 $R_y(-\pi/2)$와 복귀 펄스 $R_y(+\pi/2)$($\alpha=0$)를 쓰고 $P_\downarrow$를 읽을 때의 규약이다. 만약 두 번째 펄스도 첫 펄스와 똑같이 $R_y(-\pi/2)$(또는 두 번 모두 $+X_{\pi/2}$)로 걸면 $\phi=0$에서 전체가 $\pi$ 펄스가 되어 $|0\rangle\to|1\rangle$로 뒤집히므로, $P_\downarrow$를 읽으면 $p_{\mathrm{off}}-A\cos\phi$처럼 마이너스 부호가, $P_\uparrow$를 읽으면 $p_{\mathrm{off}}+A\cos\phi$처럼 플러스 부호가 나타난다. 또한 회전 좌표계의 누적 위상 $\phi=2\pi(f_L-f_{\mathrm{LO}})\tau$는 기준 발진기 $f_{\mathrm{LO}}$에 직접 의존한다. 같은 스핀이라도 $f_{\mathrm{LO}}$를 더 가깝게 맞추면 $\phi$가 줄고, $f_{\mathrm{LO}}>f_L$로 넘기면 $\phi$의 부호 자체가 뒤집힌다.

**예제 3.1. 네 분석 위상으로 감긴 위상 복원하기.** 스핀의 라모어 주파수가 $f_L=50.2\,\mathrm{MHz}$, 기준 발진기가 $f_{\mathrm{LO}}=50.0\,\mathrm{MHz}$라 하자($\Delta f=+0.20\,\mathrm{MHz}$). 자유 진화 시간 $\tau_1=625\,\mathrm{ns}$($0.625\,\mu\mathrm s$) 동안 실험실에서는 스핀이 $31.375$바퀴, 기준 발진기가 $31.250$바퀴 돌므로 회전 좌표계 누적 위상은 $\phi = 2\pi(0.20\,\mathrm{MHz})(0.625\,\mu\mathrm s) = \pi/4\,\mathrm{rad}$($45^\circ$)다. $p_{\mathrm{off}}=0.50$, $A=0.40$(대비 $V=0.80$)인 규약에서 네 측정 확률은
$$
p(0)\simeq 0.7828,\quad p(\pi/2)\simeq 0.7828,\quad p(\pi)\simeq 0.2172,\quad p(3\pi/2)\simeq 0.2172
$$
이다. 따라서 $C=p(0)-p(\pi)=0.5657$, $S=p(\pi/2)-p(3\pi/2)=0.5657$이고 $\hat\phi=\operatorname{atan2}(S,C)=+\pi/4\,\mathrm{rad}$를 복원한다. 반면 대기 시간을 $\tau_2=5625\,\mathrm{ns}$($5.625\,\mu\mathrm s$)로 늘리면 실제 위상은 $2\pi+\pi/4$로 한 바퀴 더 돌았지만, 네 확률과 복원값은 여전히 $+\pi/4$로 구별되지 않는다(그림 3.2(a)).

### 물리적 $Z$ 회전과 가상 $Z$ 보정(virtual-$Z$ gate)

$z$축 둘레의 위상 회전 $R_z(\varphi)=\exp(-i\frac{\varphi}{2}\sigma_z)$을 구현하는 방법은 두 가지다.

- **물리적 $Z$ 회전:** 구동을 끈 채 일정 시간 기다리거나(회전 좌표계 디튜닝 $\delta\tau$), 플런저 전압 펄스로 제만 간격을 잠깐 바꿔($\Delta f_L\,t$) 실제 동적 위상을 쌓는다. 대기 시간 동안 탈위상이 누적되고 전압 펄스 오차가 섞인다.
- **가상 $Z$ 보정(virtual-$Z$ gate):** 스핀을 물리적으로 돌리는 대신, **그 시점 이후에 가하는 모든 마이크로파 펄스의 기준 위상 $\phi_{\mathrm{mw}}$를 소프트웨어로 $-\varphi$만큼 이동**시킨다. 회전 좌표계의 가로축 기준을 반대 방향으로 $\varphi$ 돌리는 것은 스핀 상태를 $+\varphi$ 돌리는 것과 수학적으로 동일하다($G(\phi_{\mathrm{mw}})R_z(\varphi) = R_z(\varphi)\,G(\phi_{\mathrm{mw}}-\varphi)$). 실행 시간은 $0\,\mathrm{ns}$, 물리적 게이트 오차는 $0\%$이며, 3.4절의 두 큐비트 CZ 보정과 13장의 셔틀링 위상 보정에서 핵심 도구로 쓰인다.

## 3.2 결맞음($T_1, T_2^*, T_2^{\mathrm{Hahn}}$)과 무작위 벤치마킹(RB) {#sec-coherence}

### 에너지 이완 $T_1$과 자유 유도 탈위상 $T_2^*$

- **$T_1$(에너지 이완 시간):** 들뜬 상태 $|\uparrow\rangle$로 준비한 뒤 구동을 끄고 기다릴 때, 스핀이 포논 등 환경에 에너지를 내놓고 바닥 상태 $|\downarrow\rangle$로 떨어지는 점유율 수명이다. 단순 지수 모형에서 $P_\uparrow(t)=P_\uparrow(0)e^{-t/T_1}$로 감쇠한다. $T_1$은 에너지(인구수) 수명이며, 중첩 상태의 위상 수명과 직접 같지 않다.
- **$T_2^*$(Ramsey 자유 유도 탈위상 시간):** 분석 위상을 고정(예: $\alpha=0$)한 채 자유 진화 시간 $\tau$를 늘리며 Ramsey 진동(fringe)을 기록할 때, 반복 평균 신호의 대비가 줄어드는 시간 척도다. 단순 마르코프 모형에서는 $1/T_2 = 1/(2T_1) + 1/T_\varphi$로 에너지 이완과 순수 탈위상($T_\varphi$)을 연결하지만, 실제 실리콘 소자의 $T_2^*$는 주로 **시행(shot)마다 천천히 바뀌는 저주파(준정적, quasi-static) 주파수 요동**에 의해 지배된다.

**단일 시행의 순수 상태와 반복 평균의 가우시안 감쇠.** 한 번의 시행(수 $\mu\mathrm s$) 동안에는 느린 $1/f$ 전하 잡음이나 잔여 핵스핀 요동이 거의 상수 $\delta f$로 얼어붙어 있다. 따라서 **단일 시행 안에서는 스핀이 블로흐 구 표면의 순수 상태**를 유지하며, 의도적 디튜닝 $\Delta f = f_{L,0}-f_{\mathrm{LO}}$에 잡음 $\delta f$가 더해진 총 위상 $\phi_{\mathrm{tot}}=2\pi\Delta f\tau + 2\pi\delta f\tau$를 쌓는다. $\alpha=0$에서의 조건부 확률은
$$
p(\tau\mid\delta f) = p_{\mathrm{off}} + A\cos\bigl(2\pi\Delta f\,\tau + 2\pi\delta f\,\tau\bigr)
$$
다. 그러나 확률을 얻기 위해 수 초 동안 수천 번의 시행을 반복 평균하면, 시행마다 평균 $0$, 표준편차 $\sigma_f$인 정규분포 $\mathcal N(0,\sigma_f^2)$에서 뽑힌 $\delta f$에 대해 적분 평균을 취하게 된다.

$$
\mathbb E\!\left[\cos(2\pi\delta f\,\tau)\right]
= \int_{-\infty}^{\infty}\frac{1}{\sqrt{2\pi}\,\sigma_f}
  e^{-\delta f^2/(2\sigma_f^2)}\cos(2\pi\delta f\,\tau)\,d(\delta f)
= e^{-2\pi^2\sigma_f^2\tau^2}
= e^{-(\tau/T_2^*)^2}.
$$

지수부를 비교하면 **준정적 가우시안 잡음에서의 $T_2^*$ 공식**을 얻는다.

$$
T_2^* = \frac{1}{\sqrt 2\,\pi\sigma_f} = \frac{\sqrt 2}{\sigma_\omega},
\qquad
\mathbb E\bigl[p(\tau\mid\delta f)\bigr]
= p_{\mathrm{off}} + A\,e^{-(\tau/T_2^*)^2}\cos(2\pi\Delta f\,\tau).
$$

![**그림 3.2.** Ramsey 진동의 가우시안 감쇠와 시행 간 위상 퍼짐. (a) $\Delta f=0.20\,\mathrm{MHz}$, $\sigma_f=0.05\,\mathrm{MHz}$($T_2^*\simeq 4.50\,\mu\mathrm s$)일 때 평균 Ramsey 곡선과 포락선. $\tau_1=0.625\,\mu\mathrm s$와 $\tau_2=5.625\,\mu\mathrm s$는 실제 위상이 $2\pi$ 차이 나지만 감긴 위상은 같다. (b) $\Delta f=0$에서 40회 시행의 적도면 위상 분포. $\tau=0.5\,\mu\mathrm s$에서는 위상이 모여 평균 벡터 길이가 $0.99$에 가깝지만, $\tau=10\,\mu\mathrm s$에서는 원 둘레 사방으로 흩어져 평균이 $0$으로 상쇄된다.](figures/ramsey-fringe.png){#fig-ramsey-fringe}

**예제 3.2. $\sigma_f=0.05\,\mathrm{MHz}$일 때 $T_2^*$와 짧은·긴 대기 시간의 대비.** $\sigma_f=0.05\,\mathrm{MHz}$를 대입하면 $T_2^* = 1/(\sqrt 2\,\pi\times 0.05\,\mathrm{MHz}) \simeq 4.50\,\mu\mathrm s$다. 짧은 대기 시간 $\tau=0.5\,\mu\mathrm s$에서는 오차 위상 표준편차가 $\sigma_\phi=2\pi\sigma_f\tau=0.157\,\mathrm{rad}$($9.0^\circ$)에 불과해 포락선이 $e^{-(0.5/4.50)^2}\simeq 0.988$로 거의 유지된다. 반면 $\tau=10\,\mu\mathrm s$에서는 $\sigma_\phi=\pi\,\mathrm{rad}$($180^\circ$)로 커져 각 시행의 블로흐 벡터가 적도면 사방으로 흩어지고, 포락선이 $e^{-(10/4.50)^2}\simeq 0.007$까지 떨어져 진동이 사라진다(그림 3.2(b)).

### Hahn echo: $R_x(\pi)$ 펄스로 느린 잡음을 되감기

자유 진화 전체 시간 $\tau$의 정중앙($\tau/2$)에 **$x$축(또는 $y$축) $\pi$ 펄스 $R_x(\pi)$**를 삽입한 시퀀스 $[\pi/2] - \tau/2 - [R_x(\pi)] - \tau/2 - [\pi/2]$가 **Hahn echo**다. 여기서 중간 $\pi$ 펄스는 $z$축 회전이 아니다. $z$축으로 $180^\circ$ 돌리면 위상에 $+\pi$만 더해질 뿐 오차 부호가 바뀌지 않지만, $x$축으로 $180^\circ$ 돌리면 적도면 블로흐 벡터 $(\cos\phi,\sin\phi,0)$의 $y$ 성분이 반전되어 $(\cos\phi,-\sin\phi,0)=(\cos(-\phi),\sin(-\phi),0)$, 즉 **누적 위상의 부호가 $\phi\to -\phi$로 뒤집힌다**(4장의 파울리 반교환 $\sigma_x R_z(\phi)\sigma_x = R_z(-\phi)$와 같은 원리다).

- **느린 준정적 잡음(되감기 성공):** 한 시행의 $\tau=10\,\mu\mathrm s$ 동안 $\delta f=+0.05\,\mathrm{MHz}$가 일정하게 유지되면, 전반 $5\,\mu\mathrm s$에 $+\pi/2$가 쌓이고, 중간 $R_x(\pi)$가 이를 $-\pi/2$로 뒤집은 뒤, 후반 $5\,\mu\mathrm s$에 다시 $+\pi/2$가 더해져 최종 오차 위상이 $-\pi/2+\pi/2=0$으로 완벽히 상쇄된다(그림 3.3(a)).
- **빠른 고주파 잡음(되감기 실패):** 만약 전반 $5\,\mu\mathrm s$에는 $\delta f_1=+0.05\,\mathrm{MHz}$였다가 후반 $5\,\mu\mathrm s$에 부호가 바뀌어 $\delta f_2=-0.05\,\mathrm{MHz}$가 되면, 반전된 $-\pi/2$에 다시 $-\pi/2$가 더해져 최종 오차가 $-\pi$로 오히려 두 배가 된다. 따라서 Hahn echo 시간 $T_2^{\mathrm{Hahn}}$은 느린 준정적 잡음을 제거해 보통 $T_2^*$보다 훨씬 길어지지만, $\tau$보다 빠른 고주파 잡음이나 에너지 이완 $T_1$은 없애지 못한다(그림 3.3(b)).

![**그림 3.3.** Hahn echo의 위상 되감기와 결맞음 시간 계층. (a) $\tau=10\,\mu\mathrm s$에서 준정적 잡음($\delta f_1=\delta f_2=+0.05\,\mathrm{MHz}$)은 중간 $R_x(\pi)$ 펄스로 $0$에 모이지만, 절반 사이에 부호가 바뀐 빠른 잡음($\delta f_2=-\delta f_1$)은 $-\pi$로 증폭된다. (b) 전형적인 시간 척도 비교($T_2^* < T_2^{\mathrm{Hahn}} \le 2T_1$, 교육용 예시 곡선).](figures/hahn-echo.png){#fig-hahn-echo}

| 지표 | 물리적 의미 | 대표 측정 시퀀스 | 주의할 구분점 |
|:---|:---|:---|:---|
| **$T_1$** | 들뜬 스핀 점유율의 에너지 이완 수명 | $\lvert\uparrow\rangle$ 준비 $\to$ 대기 $t$ $\to$ $Z$ 판독 | 위상 결맞음이 아니라 에너지(인구수) 수명 |
| **$T_2^*$** | 자유 유도 탈위상 시간 | Ramsey: $\pi/2 - \tau - \pi/2$ | 느린 준정적 주파수 흔들림까지 모두 포함 |
| **$T_2^{\mathrm{Hahn}}$** | 되감기 후 남는 위상 결맞음 시간 | Echo: $\pi/2 - \tau/2 - R_x(\pi) - \tau/2 - \pi/2$ | 준정적 잡음은 상쇄, 빠른 잡음·펄스 오차·$T_1$은 잔존 |
| **Clifford RB** | 무작위 Clifford 게이트 평균 충실도 | $m$개 무작위 Clifford $+ C_{\mathrm{inv}}$ | Rabi 감쇠·단일 $X_{90}$·셔틀링 충실도와 별개 |

### 무작위 벤치마킹(RB)과 SPAM 분리

단일 큐비트 **무작위 벤치마킹(randomized benchmarking, RB)**은 여러 시퀀스 길이 $m$(예: $m=1,10,25,50,100,250$)에 대해, 단일 큐비트 Clifford 군(24개 연산)에서 무작위로 뽑은 $m$개 게이트 $C_1,\dots,C_m$을 연속 실행한 뒤 마지막에 전체를 상쇄해 초기 상태로 되돌리는 역연산 $C_{\mathrm{inv}}$를 붙여 평균 생존 확률 $P(m)$을 잰다. [1]

**왜 SPAM 오차가 감쇠율 $p$와 분리되는가?** 준비 오차로 출발 블로흐 벡터 길이가 $\alpha_{\mathrm{prep}}$으로 줄어들고, Clifford 게이트 하나당 평균 탈분극 채널 $\Lambda(\rho) = p\rho + (1-p)(I/d)$($d=2^n$은 $n$-큐비트 공간 차원)이 작용해 길이가 $p$배씩 줄어들며, 마지막 판독기의 대비가 $V_{\mathrm{read}}$, 중심이 $B$라면 생존 확률은 다음과 같다.

$$
P(m) = B + \frac{V_{\mathrm{read}}}{2}\bigl(\alpha_{\mathrm{prep}} p^m\bigr)
= A\,p^m + B,
\qquad
A = \frac{\alpha_{\mathrm{prep}}V_{\mathrm{read}}}{2}.
$$

초기화와 판독 오차(SPAM)는 맨 앞과 맨 뒤 한 번씩만 들어가 상수 $A, B$만 옮기고(로그 그래프에서 절편 이동, 그림 3.4(b)), 지수의 밑(기울기) $p$는 순수하게 게이트 오차만 반영한다. 탈분극 채널의 평균 게이트 충실도는 $F_{\mathrm{avg}} = p + (1-p)/d$이므로 Clifford당 평균 오차율은 다음과 같다.

$$
r_C = 1 - F_{\mathrm{avg}} = \frac{d-1}{d}(1-p)
\xrightarrow{\;d=2\;} \frac{1-p}{2}.
$$

단일 큐비트($d=2$)에서 확률 $1-p$로 상태가 완전 혼합 상태 $I/2$가 되더라도 그중 절반은 우연히 정답 상태와 겹치므로 실제 오차는 $(1-p)/2$다.

![**그림 3.4.** 무작위 벤치마킹(RB)의 감쇠 곡선과 SPAM 분리. (a) 같은 게이트 정확도($p=0.9968$, $r_C=0.16\%$)에서 SPAM 대비 $A$만 다른 두 곡선과, 게이트 오차가 더 큰 곡선($p=0.9900$, $r_C=0.50\%$). (b) $\ln[P(m)-B]=\ln A + m\ln p$에서 SPAM은 세로 절편만 옮기고 기울기($\ln p$)는 바꾸지 않는다.](figures/rb-decay.png){#fig-rb-decay}

**예제 3.3. Clifford RB 충실도와 지표 간 경계선.** 단일 큐비트 RB 피팅에서 $p=0.9968$을 얻은 교육용 예시를 보자. 이때 $r_C=(1-0.9968)/2=0.0016$($0.16\%$)이므로 Clifford 평균 충실도는 $F_C=1-r_C=99.84\%$다(5–6장에서 실제 컨베이어 기반 RB 실험의 수치를 같은 공식으로 읽어 본다). 주의할 구분선 세 가지는 다음과 같다. ① 연속 구동 중 진폭이 줄어드는 **Rabi 감쇠**는 구동 세기 요동·가열·디튜닝이 섞여 있어 이산 게이트 충실도가 아니다. ② **Clifford 충실도**는 여러 기본 펄스($X_{90}, Y_{90}$, 가상 $Z$)의 평균이므로, 특정 $X_{90}$ 하나의 충실도를 따로 재려면 교차 RB(interleaved RB)가 필요하다. ③ Clifford RB 충실도를 **전하 운반 성공률**이나 **셔틀링만의 위상 보존 충실도**와 맞바꿔 부르면 안 된다.

## 3.3 교환 결합의 미시적 기원: 2전자 Fermi–Hubbard에서 $J(\varepsilon_2)$까지 {#sec-exchange-origin}

2장에서는 두 양자점의 교환 에너지 $J$를 주어진 매개변수로 두었다. 이제 **두 전자를 가까이 가져가면 왜, 어떻게 스핀들이 상호작용하는가**를 미시적으로 유도하자. 양자점 간 거리(수십–$100\,\mathrm{nm}$)에서 두 전자 스핀의 고전적 자기 쌍극자 상호작용은 무시할 만큼 작다. 교환 결합 $J$의 진짜 물리적 원천은 **파울리 배타 원리 $+$ 양자 터널링($t_c$) $+$ 정전 에너지($\varepsilon_2, U$)**의 조합인 **운동 교환(kinetic exchange)**이다. [2]

### 2전자 Fermi–Hubbard 모형과 페르미온 반교환

왼쪽($L$)과 오른쪽($R$) 양자점에 각각 가장 낮은 궤도·밸리 상태 하나씩만 남긴 최소 1궤도·1밸리 모형을 쓰자. 빈 이중 양자점 $(0,0)$인 **진공 상태**를 $|\mathrm{vac}\rangle$로 표기한다(큐비트 논리 상태 $|0\rangle=|\downarrow\rangle$과 혼동하지 않도록 구별한다). $c_{i\sigma}^\dagger$와 $c_{i\sigma}$는 양자점 $i\in\{L,R\}$에 스핀 $\sigma\in\{\uparrow,\downarrow\}$인 전자를 생성·소멸시키는 페르미온 연산자이며, 수 연산자는 $n_{i\sigma}=c_{i\sigma}^\dagger c_{i\sigma}$, $n_i=n_{i\uparrow}+n_{i\downarrow}$다. 2전자 **Fermi–Hubbard 해밀토니안**은 다음과 같다.

$$
H_{\mathrm{FH}}
= u_L n_L + u_R n_R
+ U_L n_{L\uparrow}n_{L\downarrow} + U_R n_{R\uparrow}n_{R\downarrow} + U_m n_L n_R
- t_c \sum_{\sigma\in\{\uparrow,\downarrow\}}
  \bigl(c_{L\sigma}^\dagger c_{R\sigma} + c_{R\sigma}^\dagger c_{L\sigma}\bigr).
$$

여기서 1장의 단일 전자 모형과 통일해 터널링 항 $H_t$의 부호를 $-t_c$($t_c>0$)로 고정했다. $(1,1)$의 정전 에너지는 $E(1,1)=u_L+u_R+U_m$, $(0,2)$의 정전 에너지는 $E(0,2)=2u_R+U_R$이므로, 1–2장과 완전히 같은 부호로 두 전자 디튜닝 $\varepsilon_2 = E(1,1)-E(0,2) = (u_L-u_R)+U_m-U_R$을 얻는다($\varepsilon_2<0$이면 $(1,1)$이 낮고, $\varepsilon_2>0$이면 $(0,2)$가 낮다).

**왜 $\langle S(0,2)\mid H_t\mid S(1,1)\rangle = -\sqrt 2\,t_c$이고 $T_0$는 $0$인가?** $(1,1)$ 단일항·삼중항과 $(0,2)$ 단일항을 생성 연산자로 쓰자. 기준 상태 $|S(0,2)\rangle$는 $\uparrow$가 앞, $\downarrow$가 뒤인 순서로 약속한다.

$$
|S(1,1)\rangle = \frac{1}{\sqrt 2}\bigl(c_{L\uparrow}^\dagger c_{R\downarrow}^\dagger - c_{L\downarrow}^\dagger c_{R\uparrow}^\dagger\bigr)|\mathrm{vac}\rangle,\qquad
|T_0(1,1)\rangle = \frac{1}{\sqrt 2}\bigl(c_{L\uparrow}^\dagger c_{R\downarrow}^\dagger + c_{L\downarrow}^\dagger c_{R\uparrow}^\dagger\bigr)|\mathrm{vac}\rangle,
$$

$$
|S(0,2)\rangle = c_{R\uparrow}^\dagger c_{R\downarrow}^\dagger|\mathrm{vac}\rangle.
$$

계산에 필요한 페르미온 규칙은 두 가지뿐이다. ① 소멸 연산자 바로 옆에 같은 생성 연산자가 오면 상쇄되고($c_{L\sigma}c_{L\sigma}^\dagger|\mathrm{vac}\rangle=|\mathrm{vac}\rangle$), 해당 스핀 전자가 없으면 $0$이 된다. ② 서로 다른 두 생성 연산자의 자리를 맞바꾸면 마이너스 부호가 붙는다($c_{R\downarrow}^\dagger c_{R\uparrow}^\dagger = -c_{R\uparrow}^\dagger c_{R\downarrow}^\dagger$). 이제 $H_t$ 중 왼쪽 전자를 오른쪽으로 옮기는 항 $\hat T_{L\to R}=-t_c(c_{R\uparrow}^\dagger c_{L\uparrow}+c_{R\downarrow}^\dagger c_{L\downarrow})$을 $|S(1,1)\rangle$의 두 항에 차례로 작용시키자.

1. 첫째 항 $+c_{L\uparrow}^\dagger c_{R\downarrow}^\dagger|\mathrm{vac}\rangle$: 여기에는 $L\downarrow$ 전자가 없으므로 $c_{R\downarrow}^\dagger c_{L\downarrow}$ 항은 $0$이 되고, $c_{R\uparrow}^\dagger c_{L\uparrow}$ 항만 살아남아 $-t_c\,c_{R\uparrow}^\dagger(c_{L\uparrow}c_{L\uparrow}^\dagger)c_{R\downarrow}^\dagger|\mathrm{vac}\rangle = -t_c|S(0,2)\rangle$를 준다.
2. 둘째 항 $-c_{L\downarrow}^\dagger c_{R\uparrow}^\dagger|\mathrm{vac}\rangle$: 마찬가지로 $c_{R\uparrow}^\dagger c_{L\uparrow}$ 항은 $0$이 되고, $c_{R\downarrow}^\dagger c_{L\downarrow}$ 항이 작용해 $+t_c\,c_{R\downarrow}^\dagger c_{R\uparrow}^\dagger|\mathrm{vac}\rangle$가 된다. 기준 순서($\uparrow$가 앞)로 맞추기 위해 두 연산자를 맞바꾸면 페르미온 반교환으로 마이너스가 하나 더 생겨 $-t_c\,c_{R\uparrow}^\dagger c_{R\downarrow}^\dagger|\mathrm{vac}\rangle = -t_c|S(0,2)\rangle$가 된다.

두 항이 **같은 부호로 보강**되고 정규화 인자 $1/\sqrt 2$를 곱하면 크기가 $\sqrt 2\,\lvert t_c\rvert$인 행렬원소를 얻는다.

$$
\langle S(0,2)\mid H_t\mid S(1,1)\rangle = -\frac{t_c}{\sqrt 2}(1 + 1) = -\sqrt 2\,t_c .
$$

반면 $|T_0(1,1)\rangle$은 가운데 부호가 $+$이므로, 첫째 항은 $-t_c|S(0,2)\rangle$, 둘째 항은 반교환 뒤 $+t_c|S(0,2)\rangle$가 되어 $(-1+1)=0$으로 완벽히 상쇄된다. 같은 궤도·밸리의 $(0,2)$ 상태로 가는 삼중항 터널 진폭은 원천적으로 $0$이며, 이것이 2장 파울리 스핀 봉쇄의 대수적 기원이다.

### 저에너지 5준위 행렬 $H_{5\times 5}$와 $H_S$ 대각화

양자점 두 개에 최저 궤도·밸리 1개씩만 고려하면 단일 전자 자리는 4개($L\uparrow, L\downarrow, R\uparrow, R\downarrow$)이고, 여기에 전자 2개를 채우는 상태는 총 $\binom{4}{2}=6$개다: $(1,1)$ 네 개($T_+, T_-, T_0, S(1,1)$), $(0,2)$ 한 개($S(0,2)$), $(2,0)$ 한 개($S(2,0)$). 우리가 다루는 $(1,1)\leftrightarrow(0,2)$ 경계 부근에서는 반대쪽 이중 점유 $S(2,0)$이 에너지적으로 매우 높고($\sim U_L+U_R-2U_m+\varepsilon_2$), 들뜬 궤도·밸리의 $T(0,2)$도 $\Delta_{\mathrm{ST}}^{(0,2)}$ 위에 있어 이를 생략하면 표준 **저에너지 5준위 공간** $\{T_+(1,1), T_-(1,1), T_0(1,1), S(1,1), S(0,2)\}$를 얻는다.

터널링 전 $(1,1)$ 기준 에너지 $E(1,1)=0$으로 두고, 평균 제만 에너지를 $\bar E_Z=(E_{Z,L}+E_{Z,R})/2$, 제만 간격 차이를 $\Delta E_Z = E_{Z,L}-E_{Z,R}$이라 하면 전체 $5\times 5$ 해밀토니안(횡자기장 기울기 $0$)은 다음과 같이 블록 대각화된다.

$$
H_{5\times 5} =
\begin{pmatrix}
+\bar E_Z & 0 & 0 & 0 & 0 \\
0 & -\bar E_Z & 0 & 0 & 0 \\
0 & 0 & 0 & \Delta E_Z/2 & 0 \\
0 & 0 & \Delta E_Z/2 & 0 & -\sqrt 2\,t_c \\
0 & 0 & 0 & -\sqrt 2\,t_c & -\varepsilon_2
\end{pmatrix}.
$$

오른쪽 아래 $3\times 3$ 블록 $\{T_0(1,1), S(1,1), S(0,2)\}$에서 2장의 구조가 한눈에 보인다. $\Delta E_Z/2$는 $T_0(1,1)$과 $S(1,1)$을 섞고, $-\sqrt 2\,t_c$는 $S(1,1)$과 $S(0,2)$를 섞는다. 이제 $\Delta E_Z=0$으로 끄면 세 삼중항은 터널링과 무관하게 분리되고, 단일항 전하 기저 $(|S(1,1)\rangle,|S(0,2)\rangle)$의 $2\times 2$ 블록 $H_S$만 남는다.

$$
H_S = \begin{pmatrix} 0 & -\sqrt 2\,t_c \\ -\sqrt 2\,t_c & -\varepsilon_2 \end{pmatrix}
= -\frac{\varepsilon_2}{2}I + \frac{\varepsilon_2}{2}\tau_z^{\mathrm S} - \sqrt 2\,t_c\,\tau_x^{\mathrm S}.
$$

여기서 $\tau_z^{\mathrm S}$와 $\tau_x^{\mathrm S}$는 두 단일항 전하 기저 $(|S(1,1)\rangle,|S(0,2)\rangle)$에 작용하는 파울리 행렬이다. 두 대각 원소($0$과 $-\varepsilon_2$)의 평균 $-\frac{\varepsilon_2}{2}$를 단위행렬 $I$에, 차이의 절반 $+\frac{\varepsilon_2}{2}$를 $\tau_z^{\mathrm S}$에 배분한 것이다. 고윳값 방정식 $\lambda(\lambda+\varepsilon_2)-2t_c^2=0$을 풀면 두 단일항 고유에너지와 간격 $\Delta E_S$를 얻는다.

$$
E_{S\pm}(\varepsilon_2) = \frac{-\varepsilon_2 \pm \Delta E_S}{2},
\qquad
\Delta E_S = \sqrt{\varepsilon_2^2 + 8t_c^2}.
$$

삼중항 $T_0(1,1)$은 터널 결합이 없어 $E=0$에 머물고, 바닥 단일항 $S_-$만 $E_{S-}<0$만큼 아래로 내려간다. 따라서 교환 에너지 $J(\varepsilon_2) = E_{T_0(1,1)} - E_{S-}(\varepsilon_2)$는 다음과 같다.

$$
J(\varepsilon_2) = \frac{\varepsilon_2 + \sqrt{\varepsilon_2^2 + 8t_c^2}}{2}.
$$

- **깊은 $(1,1)$ 영역($\varepsilon_2 < 0$, $\lvert\varepsilon_2\rvert \gg 2\sqrt 2\,\lvert t_c\rvert$):** $\sqrt{\varepsilon_2^2+8t_c^2} = \lvert\varepsilon_2\rvert\sqrt{1+8t_c^2/\varepsilon_2^2} \simeq \lvert\varepsilon_2\rvert(1+4t_c^2/\varepsilon_2^2)$를 대입하면 단측 $(0,2)$ 모형의 점근 근사식을 얻는다.
$$
J(\varepsilon_2) \simeq \frac{2t_c^2}{\lvert\varepsilon_2\rvert}.
$$
- **운동 교환의 직관 — 왜 에너지가 낮아지는가?** “$(1,1)\to(0,2)$면 오히려 좁아지는 것 아닌가?”라는 의문이 들기 쉽다. 핵심은 $(0,2)$로 완전히 이사 가는 것이 아니라, 바닥 상태가 $\alpha|S(1,1)\rangle+\beta|S(0,2)\rangle$처럼 **두 상태의 중첩**을 이룬다는 점이다. 삼중항 전자는 파울리 원리 때문에 자기 양자점(너비 $L$)에 갇혀 있어야 하지만, 단일항 전자는 이웃 양자점의 바닥 궤도까지 일부 넘나들며 두 방을 터서 쓰는 **비편재화(delocalization, $L\to 2L$)**를 얻는다. 속박된 상태에서는 평균 운동량이 $\langle p\rangle=0$이므로 운동량 표준편차의 제곱 $(\Delta p)^2=\langle p^2\rangle-\langle p\rangle^2=\langle p^2\rangle$이 곧 평균 운동에너지 $\langle K\rangle=\langle p^2\rangle/(2m)=(\Delta p)^2/(2m)$와 직결된다. 따라서 공간 폭 $\Delta x$가 넓어지면 불확정성 원리($\Delta p\sim\hbar/\Delta x$)와 완만해진 파동함수 곡률($-\frac{\hbar^2}{2m}\frac{d^2\psi}{dx^2}$)에 의해 단일항의 운동에너지가 $J(\varepsilon_2)$만큼 낮아진다.
- **$\varepsilon_2 = 0$에서의 2배 관계:** $\varepsilon_2=0$에서는 $E_{S\pm}=\pm\sqrt 2\,\lvert t_c\rvert$이므로 두 단일항의 간격은 $\Delta E_S(0) = 2\sqrt 2\,\lvert t_c\rvert$이고, $E=0$에 고정된 $T_0(1,1)$과 바닥 단일항의 간격은 $J(0)=\sqrt 2\,\lvert t_c\rvert$다. 즉 $\varepsilon_2=0$에서만 정확히 $\Delta E_S(0) = 2J(0)$이 성립한다(그림 3.5(a)).

### $H_S$의 블로흐 직각삼각형과 $(1,1)$ 전하 비중 $P_{(1,1)}(\varepsilon_2)$

$H_S$의 첫째 항 $-\frac{\varepsilon_2}{2}I$는 두 준위를 똑같이 평행이동할 뿐 고유벡터를 바꾸지 않는다. 이를 떼어 내면 유효 벡터 $\mathbf h = (h_x, h_z) = (-\sqrt 2\,t_c, \varepsilon_2/2)$가 남고, 그 크기의 두 배가 $2|\mathbf h| = \Delta E_S = \sqrt{\varepsilon_2^2+8t_c^2}$다. 터널링이 없을 때($t_c=0$)의 고유상태 $|S(1,1)\rangle, |S(0,2)\rangle$ 방향이 $\tau_z^{\mathrm S}$축이므로, 밑변을 $2h_z = \varepsilon_2$(순수 전하 분리), 높이를 $2|h_x| = 2\sqrt 2\,\lvert t_c\rvert$(터널 혼성화), 빗변을 $\Delta E_S$로 놓으면 직각삼각형의 각도 $\theta\in(0,\pi)$가 바로 정해진다(그림 3.5(c)).

$$
\cos\theta = \frac{\varepsilon_2}{\sqrt{\varepsilon_2^2 + 8t_c^2}},\qquad
\sin\theta = \frac{2\sqrt 2\,\lvert t_c\rvert}{\sqrt{\varepsilon_2^2 + 8t_c^2}}.
$$

블로흐 구 각도 $\theta$는 힐베르트 공간 회전각 $\theta/2$의 2배이며, $-t_c$ 규약($t_c>0$)에서 바닥 단일항 고유벡터는 $|S_-(\varepsilon_2)\rangle = \sin\frac{\theta}{2}|S(1,1)\rangle + \cos\frac{\theta}{2}|S(0,2)\rangle$다(극한 검산: $\varepsilon_2\to -\infty$이면 $\theta\to\pi$라 $|S(1,1)\rangle$, $\varepsilon_2=0$이면 $\theta=\pi/2$라 $50:50$ 결합 상태, $\varepsilon_2\to +\infty$이면 $\theta\to 0$이라 $|S(0,2)\rangle$). 따라서 바닥 단일항이 $(1,1)$ 전하 배치에 머물 확률 비중은 반각 공식으로 즉시 구해진다.

$$
P_{(1,1)}(\varepsilon_2) = \sin^2\frac{\theta}{2}
= \frac{1 - \cos\theta}{2}
= \frac{1}{2}\!\left(1 - \frac{\varepsilon_2}{\sqrt{\varepsilon_2^2 + 8t_c^2}}\right).
$$

![**그림 3.5.** 2전자 Fermi–Hubbard 5준위 모형, 교환 결합 $J(\varepsilon_2)$, 그리고 $H_S$의 블로흐 기하학. (a) $t_c=10\,\mu\mathrm{eV}$에서의 5준위 스펙트럼($T_\pm$는 예시로 $\pm 20\,\mu\mathrm{eV}$ 표시). $\varepsilon_2=0$에서 $\Delta E_S=2\sqrt 2|t_c|=2J(0)$. (b) $(1,1)$ 쪽의 정확한 $J(\varepsilon_2)$, 점근식 $2t_c^2/|\varepsilon_2|$, 그리고 $(1,1)$ 전하 비중 $P_{(1,1)}$. $\varepsilon_2=-50\,\mu\mathrm{eV}$에서 전하의 $93.5\%$가 $(1,1)$이지만 $J=3.72\,\mu\mathrm{eV}\gg\Delta E_Z=0.20\,\mu\mathrm{eV}$다. (c) $H_S$의 직각삼각형 기하학.](figures/exchange-hubbard.png){#fig-exchange-hubbard}

**예제 3.4. 전하의 $93.5\%$가 $(1,1)$이어도 $J$가 $\Delta E_Z$를 압도하는 경우.** $t_c=10\,\mu\mathrm{eV}$, $\Delta E_Z=0.20\,\mu\mathrm{eV}$인 이중 양자점에서 $\varepsilon_2$에 따른 정확한 $P_{(1,1)}$과 $J(\varepsilon_2)$를 계산해 보자.

| 디튜닝 $\varepsilon_2$ ($\mu\mathrm{eV}$) | $(1,1)$ 전하 비중 $P_{(1,1)}$ | 정확한 $J(\varepsilon_2)$ ($\mu\mathrm{eV}$) | 점근식 $2t_c^2/\lvert\varepsilon_2\rvert$ | $\Delta E_Z=0.20\,\mu\mathrm{eV}$와 비교 |
|:---:|---:|---:|---:|:---|
| $0$ | $50.00\%$ | $14.142$ | — | $J\gg\Delta E_Z$ (단일항·삼중항 기저) |
| $-10$ | $66.67\%$ | $10.000$ | — | $J\gg\Delta E_Z$ |
| $-50$ | $93.52\%$ | $3.723$ | $4.000$ | $J$가 약 $19$배 큼 ($J\gg\Delta E_Z$) |
| $-500$ | $99.92\%$ | $0.400$ | $0.400$ | 여전히 $J > \Delta E_Z$ |

$\varepsilon_2=-50\,\mu\mathrm{eV}$에서는 전하의 $93.52\%$가 이미 $(1,1)$에 분리되어 있지만, 나머지 $6.48\%$의 가상 $(0,2)$ 혼합만으로도 $J\simeq 3.723\,\mu\mathrm{eV}$가 생겨 $\Delta E_Z=0.20\,\mu\mathrm{eV}$보다 약 19배 크다. 따라서 “전하 센서에서 거의 $(1,1)$로 보인다”는 사실만으로 교환 결합이 꺼졌다고 단정할 수 없다. 제어 지점에서 $J\ll\Delta E_Z$를 만들려면(예: $J\simeq 0.01\,\mu\mathrm{eV}$), $\varepsilon_2=-500\,\mu\mathrm{eV}$에서 배리어 게이트를 높여 $t_c$를 $1.6\,\mu\mathrm{eV}$ 수준까지 함께 줄여야 한다($2(1.6)^2/500\simeq 0.010\,\mu\mathrm{eV}$).

### 2전자 스핀 해밀토니안 $H_J$와 $4\times 4$ 블록 대각화

$(1,1)$에 머무는 두 스핀에 대해 단일항과 삼중항의 에너지 차이 $J$를 스핀 연산자($\mathbf S_i = \boldsymbol\sigma_i/2$)로 유효 기술하면 다음과 같다.

$$
H_J = J\,\mathbf S_1\cdot\mathbf S_2 = \frac{J}{4}\bigl(\boldsymbol\sigma_1\cdot\boldsymbol\sigma_2\bigr),
\qquad
\boldsymbol\sigma_1\cdot\boldsymbol\sigma_2
= \sigma_{1z}\sigma_{2z} + 2(\sigma_1^+\sigma_2^- + \sigma_1^-\sigma_2^+).
$$

여기서 $\sigma^\pm = \frac{1}{2}(\sigma_x\pm i\sigma_y)$는 스핀 올림·내림 연산자다($\sigma^+|\downarrow\rangle=|\uparrow\rangle$, $\sigma^-|\uparrow\rangle=|\downarrow\rangle$). 총 스핀 연산자 $\mathbf S = \mathbf S_1+\mathbf S_2 = \frac{1}{2}(\boldsymbol\sigma_1+\boldsymbol\sigma_2)$를 제곱하고 $\boldsymbol\sigma_1^2=\boldsymbol\sigma_2^2=3I$를 쓰면, 모든 4차원 2스핀 기저에서 성립하는 항등식 $\mathbf S^2 = \frac{3}{2}I + \frac{1}{2}\boldsymbol\sigma_1\cdot\boldsymbol\sigma_2$, 즉

$$
\boldsymbol\sigma_1\cdot\boldsymbol\sigma_2 = 2\mathbf S^2 - 3I
$$

을 얻는다. $\mathbf S^2$의 고윳값은 $S(S+1)$이므로 단일항($S=0$)에서 $\boldsymbol\sigma_1\cdot\boldsymbol\sigma_2 = -3$($\boldsymbol\sigma_1^2+\boldsymbol\sigma_2^2=6$을 상관항 $2\boldsymbol\sigma_1\cdot\boldsymbol\sigma_2=-6$이 정확히 상쇄해 $\mathbf S^2=0$이 된다), 세 삼중항($S=1$)에서 $\boldsymbol\sigma_1\cdot\boldsymbol\sigma_2 = 2(2)-3 = +1$이다. 따라서 $H_J$의 에너지는 단일항 $-3J/4$, 삼중항 $+J/4$로, 앞서 $H_{5\times 5}$에서 잡은 영점($E_{T_0}=0, E_S=-J$)과 균일한 상수 이동 $+\frac{J}{4}I$ 차이만 나며 **단일항–삼중항 간격 $E_T - E_S = J$는 동일**하다. (문헌에 따라 $J\,\boldsymbol\sigma_1\cdot\boldsymbol\sigma_2$처럼 $1/4$ 없이 쓰는 경우도 있으므로 논문을 볼 때는 반드시 $E_T-E_S$ 정의를 확인한다.)

이제 두 양자점의 제만 항까지 합친 전체 4차원 2스핀 해밀토니안을 평균과 차이로 분해하자.

$$
H_{\mathrm{2q}}
= \frac{J}{4}(\boldsymbol\sigma_1\cdot\boldsymbol\sigma_2)
+ \frac{\bar E_Z}{2}(\sigma_{1z}+\sigma_{2z})
+ \frac{\Delta E_Z}{4}(\sigma_{1z}-\sigma_{2z}).
$$

- **평균 항 $\frac{\bar E_Z}{2}(\sigma_{1z}+\sigma_{2z})$:** $\sigma_{1z}+\sigma_{2z}=2S_z$이므로 $|T_+\rangle=|\uparrow\uparrow\rangle$에 $+\bar E_Z$, $|T_-\rangle=|\downarrow\downarrow\rangle$에 $-\bar E_Z$를 주지만, $S_z=0$인 $|S\rangle$와 $|T_0\rangle$에서는 $0$이다($|T_0\rangle$은 총 스핀 크기 $S=1$이지만 $z$축 투영 $S_z=0$이므로 균일한 자기장에 의한 이동이 없다).
- **차이 항 $\frac{\Delta E_Z}{4}(\sigma_{1z}-\sigma_{2z})$:** 평행 상태 $|T_\pm\rangle$에서는 두 스핀이 같아 $0$이고, 반평행 곱상태에서는 $(\sigma_{1z}-\sigma_{2z})|\uparrow\downarrow\rangle=+2|\uparrow\downarrow\rangle$, $(\sigma_{1z}-\sigma_{2z})|\downarrow\uparrow\rangle=-2|\downarrow\uparrow\rangle$이므로 $\langle S|(\sigma_{1z}-\sigma_{2z})|T_0\rangle=+2$, 즉 비대각 결합 $+\Delta E_Z/2$가 생긴다.

따라서 기저 $\{|T_+\rangle,|S\rangle,|T_0\rangle,|T_-\rangle\}$에서 $H_{\mathrm{2q}}$는 완전히 블록 대각화된다.

$$
H_{\mathrm{2q}} =
\begin{pmatrix}
\frac{J}{4}+\bar E_Z & 0 & 0 & 0 \\
0 & -\frac{3J}{4} & \frac{\Delta E_Z}{2} & 0 \\
0 & \frac{\Delta E_Z}{2} & \frac{J}{4} & 0 \\
0 & 0 & 0 & \frac{J}{4}-\bar E_Z
\end{pmatrix}.
$$

횡방향 자기장 항이 없으므로 $S_z=\pm 1$인 $|T_\pm\rangle$은 $S_z=0$ 블록 $\{|S\rangle,|T_0\rangle\}$과 전혀 섞이지 않고 독립적으로 분리된다.

## 3.4 교환 결합으로 만드는 두 큐비트 게이트: SWAP과 CPhase(CZ) {#sec-two-qubit-gates}

위 블록 대각 행렬 $H_{\mathrm{2q}}$는 제만 간격 차이 $\lvert\Delta E_Z\rvert$와 교환 결합 $J$의 크기 비에 따라 전혀 다른 두 가지 2큐비트 게이트를 만든다.

### $\Delta E_Z = 0$ 조건: 반평행 상태 맞바꿈(SWAP)

두 양자점의 제만 간격이 같으면($\Delta E_Z=0$), $S_z=0$ 부분공간 $\{|\uparrow\downarrow\rangle,|\downarrow\uparrow\rangle\}$의 고유상태는 $|S\rangle$($-3J/4$)과 $|T_0\rangle$($+J/4$)이며 간격은 $J$다. 초기 상태 $|\uparrow\downarrow\rangle = (|T_0\rangle+|S\rangle)/\sqrt 2$를 시간 $t$만큼 진화시키면 상대위상 $\theta = Jt/\hbar$가 쌓인다.

$$
|\psi(t)\rangle = e^{+i\frac{3Jt}{4\hbar}}
\frac{e^{-i\theta}|T_0\rangle + |S\rangle}{\sqrt 2},
\qquad
\theta = \frac{Jt}{\hbar} = 2\pi\!\left(\frac{J}{h}\right)t.
$$

- $\theta = \pi$일 때 $e^{-i\pi}=-1$이 되어 $(-|T_0\rangle+|S\rangle)/\sqrt 2 = -|\downarrow\uparrow\rangle$, 즉 두 스핀이 완전히 맞바뀌는 **SWAP** 게이트가 된다.
- $\theta = \pi/2$일 때는 곱상태를 최대 얽힘 상태로 바꾸는 **$\sqrt{\mathrm{SWAP}}$** 게이트다.
- **중요 구분:** 총 스핀 $z$성분이 보존되므로, 평행 상태 $|\uparrow\uparrow\rangle,|\downarrow\downarrow\rangle$은 고유상태로 그대로 머물고 **평행과 반평행 사이에는 전이가 일어나지 않는다**. SWAP은 오직 두 반평행 상태 $|\uparrow\downarrow\rangle \leftrightarrow |\downarrow\uparrow\rangle$ 사이의 맞바꿈(flip-flop)이다.

**$h$와 $\hbar$의 $2\pi$ 단위 함정 확인.** 주파수 단위로 $J/h = 10\,\mathrm{MHz}$가 주어졌다면 각주파수는 $J/\hbar = 2\pi(J/h) = 2\pi\times 10\,\mathrm{MHz}$다. 따라서 $t=50\,\mathrm{ns}$를 대입하면 $\theta = 2\pi\times(10\,\mathrm{MHz})\times(50\,\mathrm{ns}) = 2\pi\times 0.5 = \pi\,\mathrm{rad}$가 되어 정확히 SWAP 시간 $t_{\mathrm{SWAP}} = 1/[2(J/h)] = 50\,\mathrm{ns}$가 나온다($0.5\,\mathrm{rad}$로 잘못 계산하지 않도록 주의한다).

### $\lvert\Delta E_Z\rvert \gg J$ 조건: Flip-flop 억제와 조건부 위상(CPhase / CZ)

$S_z=0$ 곱상태 기저 $(|\uparrow\downarrow\rangle,|\downarrow\uparrow\rangle)$에서 사다리 항 $2(\sigma_1^+\sigma_2^-+\sigma_1^-\sigma_2^+)$는 비대각 원소 $+J/2$를, $\sigma_{1z}\sigma_{2z}$는 대각 원소 $-J/4$를 준다. 공통 상수 $-J/4$를 떼어 내면 블록 행렬은 $H_{\mathrm{sub}} = \frac{\Delta E_Z}{2}\tilde\sigma_z + \frac{J}{2}\tilde\sigma_x$다(여기서 $\tilde\sigma_z, \tilde\sigma_x$는 두 곱상태 $(|\uparrow\downarrow\rangle,|\downarrow\uparrow\rangle)$에 작용하는 파울리 행렬이다). 이는 디튜닝이 $\Delta E_Z$, 결합 세기가 $J$인 2준위 라비 진동과 완전히 같으므로 $|\uparrow\downarrow\rangle$에서 출발해 $|\downarrow\uparrow\rangle$로 전이할 확률은 다음과 같다(그림 3.6(a)).

$$
P_{\uparrow\downarrow\to\downarrow\uparrow}(t)
= \frac{J^2}{J^2 + \Delta E_Z^2}
  \sin^2\!\left(\frac{t}{2\hbar}\sqrt{J^2 + \Delta E_Z^2}\right),
\qquad
P_{\max} = \frac{J^2}{J^2 + \Delta E_Z^2}.
$$

$\lvert\Delta E_Z\rvert\gg J$이면 에너지 불일치 때문에 flip-flop이 강하게 억제된다(예: $\Delta E_Z/h=100\,\mathrm{MHz}, J/h=10\,\mathrm{MHz} \implies P_{\max} = 100/10100 \simeq 0.99\%$). 1차 근사에서 횡방향 항 $\sigma_{1x}\sigma_{2x}+\sigma_{1y}\sigma_{2y}$가 사라지고, 계산 기저에서 이미 대각인 **종방향(Ising) 항**만 남는다.

$$
H_{\mathrm{eff}} \simeq \frac{E_{Z,L}}{2}\sigma_{1z} + \frac{E_{Z,R}}{2}\sigma_{2z} + \frac{J}{4}\sigma_{1z}\sigma_{2z}.
$$

이제 논리 계산 기저 $(|00\rangle,|01\rangle,|10\rangle,|11\rangle) = (|\downarrow\downarrow\rangle,|\downarrow\uparrow\rangle,|\uparrow\downarrow\rangle,|\uparrow\uparrow\rangle)$에서 $U_{ZZ}(\theta)=\exp(-i\frac{\theta}{4}\sigma_{1z}\sigma_{2z})$($\theta=Jt/\hbar$)가 각 기저에 곱하는 위상을 정리해 보자.

| 논리 기저 $(\lvert q_1 q_2\rangle)$ | 스핀 상태 | $\sigma_{1z}\sigma_{2z}$ 고윳값 | 교환 에너지 이동 | 켓 위상 $\phi_{q_1 q_2}$ |
|:---:|:---:|:---:|:---:|:---:|
| $\lvert 00\rangle$ | $\lvert\downarrow\downarrow\rangle$ | $+1$ | $+J/4$ | $-\theta/4$ |
| $\lvert 01\rangle$ | $\lvert\downarrow\uparrow\rangle$ | $-1$ | $-J/4$ | $+\theta/4$ |
| $\lvert 10\rangle$ | $\lvert\uparrow\downarrow\rangle$ | $-1$ | $-J/4$ | $+\theta/4$ |
| $\lvert 11\rangle$ | $\lvert\uparrow\uparrow\rangle$ | $+1$ | $+J/4$ | $-\theta/4$ |

3.1절의 Ramsey 각도 규약($R_z(\varphi)=\exp(-i\frac{\varphi}{2}\sigma_z)$이 적도면 상태를 $+\varphi$ 회전, 즉 $\varphi = \phi_0 - \phi_1$)으로 Q2의 회전각을 읽어 보자.

- **Q1 $=|0\rangle$($\sigma_{1z}=-1$):** Q2에 작용하는 유효 연산자가 $\exp(+i\frac{\theta}{4}\sigma_{2z}) = R_{2z}(-\theta/2)$이므로 Q2의 Ramsey 위상 이동은 $\Delta\phi_2(|0\rangle) = \phi_{00}-\phi_{01} = -\theta/2$다.
- **Q1 $=|1\rangle$($\sigma_{1z}=+1$):** Q2에 작용하는 유효 연산자가 $\exp(-i\frac{\theta}{4}\sigma_{2z}) = R_{2z}(+\theta/2)$이므로 Q2의 Ramsey 위상 이동은 $\Delta\phi_2(|1\rangle) = \phi_{10}-\phi_{11} = +\theta/2$다.

Q1이 $|0\rangle$일 때도 Q2 위상이 움직이지만, 어떤 대각 2큐비트 게이트가 얽힘을 만드는지 결정하는 불변량은 두 경우의 차이인 **얽힘 위상(entangling phase)**이다(그림 3.6(b)).

$$
\phi_{\mathrm{ent}}
= \Delta\phi_2(|1\rangle) - \Delta\phi_2(|0\rangle)
= (\phi_{10}-\phi_{11}) - (\phi_{00}-\phi_{01})
= -\phi_{00} + \phi_{01} + \phi_{10} - \phi_{11}
= \theta = \frac{Jt}{\hbar}.
$$

![**그림 3.6.** 제만 간격 차이에 따른 SWAP과 CPhase 분기. (a) $J/h=10\,\mathrm{MHz}$에서 $\Delta E_Z/J$를 키울수록 $|\uparrow\downarrow\rangle\to|\downarrow\uparrow\rangle$ flip-flop 진폭이 $1/[1+(\Delta E_Z/J)^2]$로 억제된다. (b) $|\Delta E_Z|\gg J$ 영역에서 Q1 상태에 따라 갈라지는 Q2의 Ramsey 위상 이동 $\Delta\phi_2$(Q1 $=|0\rangle$에서 $-\theta/2$, Q1 $=|1\rangle$에서 $+\theta/2$). $t=50\,\mathrm{ns}$에서 $\phi_{\mathrm{ent}}=\pi$(CZ)에 도달한다.](figures/swap-vs-cphase.png){#fig-swap-cphase}

**예제 3.5. $U_{ZZ}(\pi)$에 단일 큐비트 $Z$ 보정을 붙여 표준 $\mathrm{CZ}=\operatorname{diag}(1,1,1,-1)$ 만들기.** $\theta=\pi$에서 $U_{ZZ}(\pi)=\operatorname{diag}(e^{-i\pi/4}, e^{+i\pi/4}, e^{+i\pi/4}, e^{-i\pi/4})$다. 우리 교재 규약($|0\rangle=|\downarrow\rangle$은 $\sigma_z=-1$, $|1\rangle=|\uparrow\rangle$은 $\sigma_z=+1$)에서 단일 큐비트 회전 $R_z(+\pi/2)=\exp(-i\frac{\pi}{4}\sigma_z)$는 $|0\rangle$에 $e^{+i\pi/4}$, $|1\rangle$에 $e^{-i\pi/4}$를 곱한다. 두 큐비트 모두에 $R_z(+\pi/2)$를 곱하면:
$$
\bigl(R_{1z}(+\pi/2)\otimes R_{2z}(+\pi/2)\bigr)
= \operatorname{diag}\!\bigl(e^{+i\pi/2},\; 1,\; 1,\; e^{-i\pi/2}\bigr),
$$
$$
\bigl(R_{1z}(+\pi/2)\otimes R_{2z}(+\pi/2)\bigr)\,U_{ZZ}(\pi)
= \operatorname{diag}\!\bigl(e^{+i\pi/4},\; e^{+i\pi/4},\; e^{+i\pi/4},\; e^{-i3\pi/4}\bigr)
= e^{+i\pi/4}\operatorname{diag}(1, 1, 1, -1).
$$
전역 위상 $e^{+i\pi/4}$를 제외하면 정확히 표준 **$\mathrm{CZ}$(CPhase($\pi$))** 게이트다. (만약 $|0\rangle=|\uparrow\rangle$ 규약을 쓰는 문헌이라면 $R_z$의 부호가 반대인 $R_z(-\pi/2)$가 된다.) 실제 실험에서는 Q1을 $|0\rangle$과 $|1\rangle$로 각각 두고 Q2에 Ramsey를 실행해 조건부 위상 차 $+\pi$와 여분의 단일 큐비트 $Z$ 위상(게이트 전압 이동에 따른 $f_L$ 변동 포함)을 잰 뒤, 후속 펄스의 기준 위상을 옮기는 **가상 $Z$ 보정**으로 상쇄한다.

### 실제 소자에서 최종 게이트를 결정하는 네 가지 요인

실제 실리콘 소자의 교환 펄스는 단순한 이상적 $H_J$로 끝나지 않으며 다음 네 조건을 함께 보정해야 한다.

1. **게이트 전압 ramp 속도:** CPhase에서 $J(t)$를 $\Delta E_Z$에 비해 부드럽게(단열적으로) 올렸다 내리면 flip-flop 누설이 억제된다. 반대로 급격한 사각 펄스를 걸면 $|\uparrow\downarrow\rangle$과 $|\downarrow\uparrow\rangle$이 섞이며 원치 않는 SWAP 진동이 남는다.
2. **상호작용 시간과 펄스 면적:** 누적 얽힘 위상은 사각 펄스의 $Jt/\hbar$가 아니라 펄스 전체의 적분 $\theta = \frac{1}{\hbar}\int J(t)\,dt$로 정해진다(그림 3.7(b)).
3. **국소 스핀축의 기울기:** 미세자석 때문에 두 양자점의 자기장 축이 서로 기울어져 있으면 $\sigma_{1z}\sigma_{2x}$ 같은 횡방향 결합이 섞여, 단순 위상 게이트가 아니라 상대 스핀에 따라 회전축이 달라지는 **제어 회전(controlled rotation, CR)**이 된다(4–5장의 이동 기반 2큐비트 게이트에서 다시 만난다).
4. **단일 스핀 위상 보정:** 배리어·플런저 전압을 움직일 때 각 전자의 위치가 미세하게 밀려 라모어 주파수가 변하므로, 조건부 Ramsey로 잰 단일 스핀 $Z$ 위상을 가상 $Z$ 보정으로 추적해야 한다.

## 3.5 실습. 교환 게이트로 두 스핀 얽힘 만들고 검증하기 {#sec-bell-practice}

3장의 단일 스핀 회전, 가상 $Z$ 보정, 교환 결합, 그리고 기저 변환 판독을 한데 묶어 대표적 최대 얽힘 상태인 **Bell 상태** $|\Phi^+\rangle = (|00\rangle+|11\rangle)/\sqrt 2$를 만들고 검증해 보자.

### 교과서 회로($H$–$\mathrm{CNOT}$)와 실리콘 이중 양자점 교환 펄스열

교과서 양자 회로에서는 $|00\rangle$에서 출발해 Q1에 Hadamard 게이트 $H$, 이어서 $\mathrm{CNOT}_{1\to 2}$를 걸어 $|\Phi^+\rangle$를 만든다. 실제 실리콘 이중 양자점($|\Delta E_Z|\gg J$)의 기본 2큐비트 연산은 $\mathrm{CNOT}$이 아니라 배리어 펄스가 만드는 $U_{ZZ}(\pi)$다. $\mathrm{CNOT} = (I\otimes H)\,\mathrm{CZ}\,(I\otimes H)$ 관계와 단일 스핀 $Y$ 회전을 조합하면, 우리 규약($|0\rangle=|\downarrow\rangle$)에서 다음 4단계로 정확히 $|\Phi^+\rangle$를 생성할 수 있다(그림 3.7).

1. **초기화 및 단일 스핀 회전:** $|00\rangle=|\downarrow\downarrow\rangle$을 준비한 뒤, Q1에 $R_y(-\pi/2)$($|0\rangle\to|+\rangle=(|0\rangle+|1\rangle)/\sqrt 2$), Q2에 $R_y(+\pi/2)$($|0\rangle\to|-\rangle=(|0\rangle-|1\rangle)/\sqrt 2$)를 가한다.
2. **배리어 교환 펄스 $J(t)$:** 배리어 전압을 부드럽게 올려 $\theta = \frac{1}{\hbar}\int J(t)\,dt = \pi$가 되도록 $U_{ZZ}(\pi)$를 실행한다.
3. **가상 $Z$ 보정:** 양쪽 큐비트에 소프트웨어 가상 $Z$($+\pi/2$ + 전압 이동 보정 위상)를 적용해 정확한 $\mathrm{CZ}$를 완성한다. 상태는 $(|0\rangle|-\rangle + |1\rangle|+\rangle)/\sqrt 2$가 된다.
4. **Q2 마무리 회전:** Q2에 $R_y(-\pi/2)$를 걸면 $R_y(-\pi/2)|-\rangle = |0\rangle$, $R_y(-\pi/2)|+\rangle = |1\rangle$이므로 최종 상태가 정확히 $|\Phi^+\rangle = (|00\rangle+|11\rangle)/\sqrt 2$가 된다.

![**그림 3.7.** Bell 상태 $|\Phi^+\rangle$ 생성 회로와 실리콘 이중 양자점 구현. (a) 교과서의 $H$–$\mathrm{CNOT}$ 회로(위)와 단일 스핀 $Y$ 회전, 배리어 교환 펄스 $U_{ZZ}(\pi)$, 가상 $Z$ 보정으로 구현한 실제 시퀀스(아래). (b) 비단열 flip-flop을 줄이기 위해 모서리를 완만하게 깎은 교환 펄스 $J(t)/h$(최대 $10\,\mathrm{MHz}$, 유효 폭 $50\,\mathrm{ns}$)와 누적 위상 $\theta(t)\to\pi$.](figures/bell-circuit-pulse.png){#fig-bell-pulse}

### 왜 $Z\otimes Z$ 판독만으로는 얽힘을 증명할 수 없는가

이제 만든 Bell 상태 $\rho_{\mathrm{Bell}} = |\Phi^+\rangle\langle\Phi^+|$와, $50\%$ 확률로 $|00\rangle$이거나 $50\%$ 확률로 $|11\rangle$인 **고전적 혼합 상태** $\rho_{\mathrm{mix}} = \frac{1}{2}|00\rangle\langle 00| + \frac{1}{2}|11\rangle\langle 11|$을 비교해 보자.

$$
\rho_{\mathrm{Bell}} = \frac{1}{2}\begin{pmatrix}1&0&0&1\\0&0&0&0\\0&0&0&0\\1&0&0&1\end{pmatrix},
\qquad
\rho_{\mathrm{mix}} = \frac{1}{2}\begin{pmatrix}1&0&0&0\\0&0&0&0\\0&0&0&0\\0&0&0&1\end{pmatrix}.
$$

- **$Z\otimes Z$ 기저 측정(구별 불가):** 두 밀도행렬의 대각 원소가 완전히 같으므로 $Z$ 기저에서는 두 상태 모두 $P(00)=0.50$, $P(11)=0.50$, $P(01)=P(10)=0$, 즉 $\langle Z\otimes Z\rangle = +1$로 똑같은 통계를 낸다(그림 3.8(a)).
- **$X\otimes X$ 기저 측정(결맞음 확인):** $|\Phi^+\rangle$을 $X$ 고유기저 $|\pm\rangle=(|0\rangle\pm|1\rangle)/\sqrt 2$로 다시 쓰면 $|\Phi^+\rangle = (|++\rangle+|--\rangle)/\sqrt 2$다. 즉 $|\Phi^+\rangle$은 $X\otimes X$ 측정에서도 두 큐비트 결과가 항상 같아 $P(++)=P(--)=0.50$, $P(XX=+1)=1.00$ ($\langle X\otimes X\rangle=+1$)을 준다. 반면 비대각 결맞음 항 $|00\rangle\langle 11|$이 없는 고전적 혼합 $\rho_{\mathrm{mix}}$는 네 결과 $|++\rangle,|+-\rangle,|-+\rangle,|--\rangle$가 모두 $0.25$씩 나와 $P(XX=+1)=P(XX=-1)=0.50$ ($\langle X\otimes X\rangle=0$)이 된다(그림 3.8(b)).

실제 소자에서는 $Z$ 판독 직전에 두 큐비트 모두에 $R_y(+\pi/2)$ 펄스를 걸어 $X\otimes X$ 상관을 읽고, $R_x(+\pi/2)$ 펄스를 걸어 $Y\otimes Y$ 상관을 읽는다($R_x(+\pi/2)^\dagger\sigma_z R_x(+\pi/2)=+\sigma_y$).

![**그림 3.8.** Bell 상태 $|\Phi^+\rangle$와 고전적 혼합 $\rho_{\mathrm{mix}}$의 기저별 판독 통계. (a) $Z\otimes Z$ 기저에서는 두 상태 모두 $00$과 $11$이 각 $50\%$로 완전히 같다. (b) 판독 직전 두 큐비트에 $R_y(+\pi/2)$를 걸어 $X\otimes X$ 기저로 읽으면, $|\Phi^+\rangle$은 $++$와 $--$만 나와 $\langle X\otimes X\rangle=+1$인 반면 $\rho_{\mathrm{mix}}$는 네 결과가 $25\%$씩 고르게 퍼져 $\langle X\otimes X\rangle=0$이 된다.](figures/bell-verification.png){#fig-bell-verify}

**완전한 상태 토모그래피와 실제 실험 사례.** $\langle Z\otimes Z\rangle$와 $\langle X\otimes X\rangle$ 두 상관만으로도 $|\Phi^+\rangle$과 고전적 혼합 $\rho_{\mathrm{mix}}$를 가를 수 있으며, $|\Phi^+\rangle$에 대한 정확한 상태 충실도는 $F_{\Phi^+} = \frac{1}{4}\bigl(1 + \langle X\otimes X\rangle - \langle Y\otimes Y\rangle + \langle Z\otimes Z\rangle\bigr)$로 주어진다. 임의의 2큐비트 밀도행렬 전체를 재구성하려면 $IX, XI, XX, XY, \dots, ZZ$까지 15개의 파울리 상관 기댓값을 모두 측정하는 **2큐비트 상태 토모그래피(two-qubit state tomography)**가 필요하다.

**논문에서 확인하기.** Petta 등(2005)은 반도체 이중 양자점에서 교환 결합에 의한 결맞은 스핀 조작을 최초로 시연했고 [3], Veldhorst 등(2014)은 $^{28}\mathrm{Si}$ MOS 소자에서 긴 결맞음 시간과 높은 단일 큐비트 RB 충실도를 입증했다 [4]. Watson 등(2018)은 Si/SiGe 이중 양자점에서 $|\Delta E_Z|\gg J$ 조건의 교환 기반 CZ 게이트와 단일 스핀 EDSR 회전을 결합해 네 가지 Bell 상태를 생성하고 2큐비트 상태 토모그래피로 얽힘 충실도($85\text{--}89\%$)를 직접 검증했다 [5]. 이어지는 4–5장에서는 이 정지 양자점의 위상 누적과 교환 결합을 **전자를 공간적으로 이동시키는 셔틀링(shuttling)**으로 확장한다. [6]

~~~{=latex}
\Needspace{55mm}
~~~

## 이해 확인 (개념 점검)

1. **Ramsey 간섭계와 네 분석 위상.** $Z$ 기저 판독만으로 스핀의 상대위상을 알 수 없는 이유는 무엇인가? Ramsey 간섭계에서 마지막 펄스의 분석 위상 $\alpha$를 네 개($0,\pi/2,\pi,3\pi/2$) 쓰는 이유와, 그 결과 얻을 수 있는 위상 정보의 근본 한계($\bmod\,2\pi$)를 설명하라.
2. **마이크로파 위상과 물리적·가상 $Z$ 회전.** EDSR에서 $+X_{\pi/2}$와 $+Y_{\pi/2}$ 펄스를 구분하는 물리적 손잡이는 전자기파의 공간 편광인가, 파형의 시간 위상인가? 또 물리적 $Z$ 회전과 가상 $Z$ 보정(virtual-$Z$ gate)의 구현 방식 및 오차 차이를 비교하라.
3. **결맞음 지표($T_1, T_2^*, T_2^{\mathrm{Hahn}}$)와 RB 충실도.** $T_1$, $T_2^*$, Hahn echo의 물리적 차이를 설명하고, Hahn echo에서 중간 $\pi$ 펄스가 왜 $z$축이 아니라 $x$축(또는 $y$축) 회전이어야 하며 어떤 잡음은 되감지 못하는지 답하라. 또 RB의 Clifford 충실도를 단일 $X_{90}$ 충실도나 셔틀링 충실도와 구분해야 하는 이유를 설명하라.
4. **교환 결합 $J$의 물리적 원천과 5준위 모형.** 두 전자 사이의 교환 결합 $J$가 자기 쌍극자력이 아니라 운동 교환(kinetic exchange)인 이유를 비편재화($L\to 2L$)와 속박 상태 운동에너지($\langle K\rangle=(\Delta p)^2/(2m)$)로 설명하라. 또 왜 $(1,1)\leftrightarrow(0,2)$ 경계 근처 저에너지 공간이 5준위이며, 전하의 $93.5\%$가 $(1,1)$에 머물러도 $J$가 $0$이 아닌 이유를 말하라.
5. **SWAP과 CPhase(CZ)의 분기 및 단일 큐비트 보정.** 같은 교환 해밀토니안 $H_J=\frac{J}{4}(\boldsymbol\sigma_1\cdot\boldsymbol\sigma_2)$에서 $\Delta E_Z=0$일 때와 $\lvert\Delta E_Z\rvert\gg J$일 때 각각 어떤 2큐비트 게이트가 나타나며, 계산 기저 점유율 관점에서 무엇이 다른가? (SWAP이 평행과 반평행 사이의 전이가 아님을 분명히 짚어라.) 또 순수 $U_{ZZ}(\pi)$가 표준 CZ가 되려면 왜 단일 큐비트 $Z$ 보정이 필요한가?
6. **Bell 상태 $|\Phi^+\rangle$와 고전적 혼합의 판별.** $|\Phi^+\rangle=(|00\rangle+|11\rangle)/\sqrt 2$과 $\rho_{\mathrm{mix}}=\frac{1}{2}|00\rangle\langle 00|+\frac{1}{2}|11\rangle\langle 11|$을 $Z\otimes Z$ 기저만으로 구별할 수 없는 이유와, 실제 소자에서 $X\otimes X$ 상관을 측정해 두 상태를 가르는 절차를 설명하라.

~~~{=latex}
\newpage
~~~

## 계산 연습 문제

**문제 1. 네 분석 위상을 이용한 Ramsey 위상과 대비 추출.** 어떤 Ramsey 실험에서 네 분석 위상에 대한 측정 확률이 $p(0)=0.72$, $p(\pi)=0.28$, $p(\pi/2)=0.88$, $p(3\pi/2)=0.12$로 얻어졌다. (a) 직교 성분 $C, S$와 감긴 위상 $\hat\phi$($\mathrm{rad}$ 및 도)를 구하라. (b) 진동 중심 $p_{\mathrm{off}}$, 진폭 $A$, 대비 $V=2A$를 구하라. (c) 이 결과만으로 실제 누적 위상이 $\hat\phi$인지 $\hat\phi+2\pi$인지 확정할 수 있는지 답하라.

**문제 2. $T_1$ 이완과 가우시안 준정적 잡음의 $T_2^*$.** (a) 초기 들뜬 상태 점유율이 $1$이고 $T_1=2.0\,\mathrm{ms}$인 단순 이완 모형에서 $t=2.0\,\mathrm{ms}$ 후 점유율 $P_\uparrow$를 구하라. 이 결과만으로 $T_2^*$를 알 수 없는 이유는 무엇인가? (b) 준정적 주파수 잡음 표준편차가 $\sigma_f=0.08\,\mathrm{MHz}$일 때 $T_2^*$를 구하고, 자유 진화 시간 $\tau=5.0\,\mu\mathrm s$에서 Ramsey 진동 포락선이 초기 대비의 몇 $\%$로 줄어드는지 계산하라.

**문제 3. RB 감쇠율과 SPAM 분리.** 단일 큐비트 Clifford RB에서 $P(m)=Ap^m+B$를 피팅해 $p=0.9968$, $B=0.50$을 얻었다. (a) Clifford당 평균 오차율 $r_C$와 충실도 $F_C$를 구하라. (b) 판독 대비가 달라져 $A=0.45$인 소자와 $A=0.30$인 소자가 같은 $p=0.9968$을 보일 때, $m=100$에서의 생존 확률 $P(100)$을 각각 계산하고 왜 두 소자의 게이트 정확도가 같다고 판정하는지 설명하라.

**문제 4. Fermi–Hubbard $J(\varepsilon_2)$, 전하 비중, 블로흐 각도.** $t_c=10\,\mu\mathrm{eV}$인 이중 양자점에서 $\varepsilon_2=-50\,\mu\mathrm{eV}$와 $\varepsilon_2=-500\,\mu\mathrm{eV}$ 각각에 대해 (a) 두 단일항 간격 $\Delta E_S$, (b) 정확한 교환 에너지 $J(\varepsilon_2)$와 점근 근사 $2t_c^2/\lvert\varepsilon_2\rvert$, (c) 바닥 단일항의 $(1,1)$ 전하 비중 $P_{(1,1)}$과 블로흐 각도 $\theta$를 구하라.

**문제 5. SWAP 시간, $h$ 대 $\hbar$ 검산, 그리고 flip-flop 억제.** 교환 결합이 주파수 단위로 $J/h = 8.0\,\mathrm{MHz}$이다. (a) $\Delta E_Z=0$에서 완전한 SWAP과 $\sqrt{\mathrm{SWAP}}$에 필요한 상호작용 시간 $t_{\mathrm{SWAP}}$, $t_{\sqrt{\mathrm{SWAP}}}$을 $\mathrm{ns}$ 단위로 구하라. (b) 제만 간격 차이가 $\Delta E_Z/h = 80\,\mathrm{MHz}$일 때, $|\uparrow\downarrow\rangle$에서 $|\downarrow\uparrow\rangle$로 넘어가는 최대 flip-flop 확률 $P_{\max}$를 구하라.

**문제 6. 조건부 Ramsey를 이용한 CZ 얽힘 위상 및 가상 $Z$ 교정.** $|\Delta E_Z|\gg J$ 영역에서 배리어 교환 펄스를 가한 뒤 Q2에 Ramsey를 수행했더니, Q1이 $|0\rangle$일 때 Q2의 누적 위상이 $-1.20\,\mathrm{rad}$, Q1이 $|1\rangle$일 때 $+1.94\,\mathrm{rad}$로 측정되었다. (a) 두 경우의 위상 차가 CZ의 얽힘 위상 조건을 만족하는지 확인하라. (b) Q1이 $|0\rangle$일 때 Q2의 여분 위상을 상쇄하려면 Q2에 어떤 각도의 가상 $Z$ 보정을 적용해야 하는가?

**문제 7. Bell 상태 $|\Phi^+\rangle$ 충실도와 고전적 혼합 비교.** 2큐비트 실험에서 $\langle Z\otimes Z\rangle=+0.92$, $\langle X\otimes X\rangle=+0.86$, $\langle Y\otimes Y\rangle=-0.84$가 측정되었다. (a) 공식 $F_{\Phi^+}=\frac{1}{4}(1+\langle X\otimes X\rangle-\langle Y\otimes Y\rangle+\langle Z\otimes Z\rangle)$를 이용해 $|\Phi^+\rangle$에 대한 상태 충실도를 구하라. (b) 고전적 혼합 $\rho_{\mathrm{mix}}=\frac{1}{2}|00\rangle\langle 00|+\frac{1}{2}|11\rangle\langle 11|$의 $\langle Z\otimes Z\rangle$, $\langle X\otimes X\rangle$, $\langle Y\otimes Y\rangle$와 $F_{\Phi^+}$를 구하고, $F_{\Phi^+}>0.5$가 얽힘의 기준이 되는 이유와 연결하라.

## 이해 확인 해설

**1번 해설.**
- **$Z$ 기저 판독의 한계:** $|\psi\rangle=\alpha|\uparrow\rangle+\beta e^{i\phi}|\downarrow\rangle$를 $Z$ 기저로 측정하면 확률이 $|\alpha|^2$와 $|\beta|^2$뿐이어서 상대위상 $\phi$가 사라진다. Ramsey의 두 번째 $\pi/2$ 펄스가 적도면 위상 $\phi$를 극축 점유율 차이로 변환한다.
- **네 분석 위상과 $2\pi$ 감김:** $p(\alpha)=p_{\mathrm{off}}+A\cos(\phi-\alpha)$에서 마주 보는 쌍의 차이 $C=p(0)-p(\pi)=2A\cos\phi$와 $S=p(\pi/2)-p(3\pi/2)=2A\sin\phi$를 취하면 미지의 중심선 $p_{\mathrm{off}}$가 소거된다. 이어 $\operatorname{atan2}(S,C)$를 취하면 대비 인자 $2A$도 소거되며 네 사분면이 정확히 확정된다. 그러나 삼각함수의 주기성 때문에 $\phi$와 $\phi+2\pi n$은 동일한 네 확률을 주므로, 단일 $\tau$ 측정에서는 $2\pi$를 법으로 한 감긴 위상만 알 수 있다.

**2번 해설.**
- **회전축 결정 손잡이:** 공간 편광 방향을 바꾸는 것이 아니라, **같은 게이트/안테나에 인가하는 교류 파형의 시간 위상 $\phi_{\mathrm{mw}}$**를 $90^\circ$ 이동시켜 회전 좌표계의 가로축을 $x$에서 $y$로 바꾼다.
- **물리적 $Z$ 대 가상 $Z$:** 물리적 $Z$ 회전은 자유 진화 대기나 디튜닝 펄스로 동적 위상을 실제로 누적하므로 실행 시간이 필요하고 탈위상·펄스 오차가 들어온다. 반면 가상 $Z$ 보정은 후속 마이크로파 펄스의 소프트웨어 기준 위상 $\phi_{\mathrm{mw}}$만 옮기므로 소요 시간이 $0\,\mathrm{ns}$이고 추가 물리 오차가 없다.

**3번 해설.**
- **세 시간 척도:** $T_1$은 들뜬 스핀 점유율이 바닥으로 떨어지는 에너지 이완 수명, $T_2^*$는 느린 준정적 주파수 흔들림까지 모두 포함된 반복 평균 Ramsey 대비 감쇠 시간, $T_2^{\mathrm{Hahn}}$은 자유 진화 중간에 $\pi$ 펄스를 넣어 느린 준정적 잡음을 되감은 뒤 남는 위상 결맞음 시간이다.
- **Hahn echo의 회전축과 한계:** 중간 $\pi$ 펄스는 $x$축(또는 $y$축) 회전 $R_x(\pi)$이어야 적도면 벡터의 $y$ 성분을 반전시켜 누적 오차 위상을 $\phi\to -\phi$로 뒤집는다($z$축 회전은 위상에 $\pi$만 더해 상쇄가 안 된다). 다만 전반 $\tau/2$와 후반 $\tau/2$ 사이에 값이 바뀌는 빠른 고주파 잡음이나 에너지 이완 $T_1$, 펄스 자체 오차는 되감지 못한다.
- **RB 충실도 구분:** RB는 무작위 Clifford 시퀀스 길이에 따른 평균 감쇠율 $p$를 재어 SPAM과 분리된 Clifford 평균 정확도를 준다. 이는 연속 구동 Rabi 감쇠와 다르며, 특정 단일 게이트 $X_{90}$ 정확도(교차 RB 필요)나 셔틀링의 전하·위상 보존 충실도와 맞바꿔 쓸 수 없다.

**4번 해설.**
- **운동 교환의 원천:** 양자점 간 거리에서 두 전자의 자기 쌍극자 상호작용은 무시할 수준이다. 스핀이 단일항이면 $(0,2)$로의 완전한 이동이 아니라 $\alpha|S(1,1)\rangle+\beta|S(0,2)\rangle$ 중첩으로 두 양자점을 터서 쓰는 비편재화($L\to 2L$)가 일어난다. 속박 상태는 $\langle p\rangle=0$이므로 $\langle K\rangle=\langle p^2\rangle/(2m)=(\Delta p)^2/(2m)$이며, 공간이 넓어질수록 $\Delta p$와 파동함수 곡률이 줄어 운동 에너지가 $J(\varepsilon_2)$만큼 낮아진다. 반면 삼중항은 파울리 원리로 $(0,2)$ 바닥 궤도 터널링이 봉쇄되어 에너지가 내려가지 않는다.
- **5준위 공간과 $P_{(1,1)}=93.5\%$:** 두 점 최저 궤도의 4자리에 전자 2개를 넣는 총 $\binom{4}{2}=6$개 상태 중, $(1,1)\leftrightarrow(0,2)$ 경계에서 에너지가 매우 높은 $S(2,0)$을 제외하면 $\{T_+,T_-,T_0,S(1,1),S(0,2)\}$ 5준위가 표준 최소 공간이다. $\varepsilon_2=-50\,\mu\mathrm{eV}$에서 전하의 $93.5\%$가 $(1,1)$에 있더라도 남은 $6.5\%$의 가상 $(0,2)$ 혼합이 $J\simeq 3.72\,\mu\mathrm{eV}$를 만들어 $\Delta E_Z=0.20\,\mu\mathrm{eV}$를 크게 압도한다.

**5번 해설.**
- **SWAP 대 CPhase:** $\Delta E_Z=0$에서는 $|S\rangle$과 $|T_0\rangle$이 고유상태이며 간격 $J$로 상대위상이 돌아 **두 반평행 상태 $|\uparrow\downarrow\rangle \leftrightarrow |\downarrow\uparrow\rangle$ 사이에서만** 점유율이 맞바뀌는 SWAP이 일어난다(총 스핀 투영 보존 때문에 평행과 반평행 사이 전이는 절대 일어나지 않는다). 반면 $\lvert\Delta E_Z\rvert\gg J$에서는 에너지 불일치로 flip-flop이 $J^2/(J^2+\Delta E_Z^2)$로 억제되고, 네 계산 기저 점유율은 그대로 유지된 채 종방향 항 $\frac{J}{4}\sigma_{1z}\sigma_{2z}$가 Q1 $=|0\rangle$에서 $-\theta/2$, Q1 $=|1\rangle$에서 $+\theta/2$의 조건부 위상(CPhase)을 누적한다.
- **단일 큐비트 $Z$ 보정:** $U_{ZZ}(\pi)=\operatorname{diag}(e^{-i\pi/4},e^{+i\pi/4},e^{+i\pi/4},e^{-i\pi/4})$는 얽힘 위상이 $\pi$이지만 첫 원소와 마지막 원소가 같고 $|0\rangle$일 때도 위상이 $-\pi/2$ 돈다. 우리 규약($|0\rangle=|\downarrow\rangle$)에서 양쪽 큐비트에 $R_z(+\pi/2)$를 곱하면 전역 위상 $e^{+i\pi/4}$를 제외하고 정확히 표준 $\mathrm{CZ}=\operatorname{diag}(1,1,1,-1)$이 된다.

**6번 해설.**
- **$Z\otimes Z$ 동일 통계:** $\rho_{\mathrm{Bell}}=|\Phi^+\rangle\langle\Phi^+|$와 $\rho_{\mathrm{mix}}=\frac{1}{2}|00\rangle\langle 00|+\frac{1}{2}|11\rangle\langle 11|$은 계산 기저의 대각 원소가 모두 $(0.5,0,0,0.5)$로 같으므로, $Z\otimes Z$ 판독 통계($\langle Z\otimes Z\rangle=+1$)만으로는 구별할 수 없다.
- **$X\otimes X$ 상관 검증:** $|\Phi^+\rangle=(|++\rangle+|--\rangle)/\sqrt 2$에는 비대각 결맞음 항 $|00\rangle\langle 11|$이 살아 있어 $X\otimes X$ 기저에서 $++$와 $--$만 각 $50\%$ 나오고($\langle X\otimes X\rangle=+1$), $\rho_{\mathrm{mix}}$는 네 결과가 $25\%$씩 고르게 나온다($\langle X\otimes X\rangle=0$). 실제 소자에서는 $Z$ 판독 직전에 두 큐비트 모두에 $R_y(+\pi/2)$ 회전을 걸어 $X$ 기저를 $Z$ 기저로 옮긴 뒤 판독한다.

~~~{=latex}
\newpage
~~~

## 계산 연습 문제 풀이

**문제 1 풀이.**
(a) 직교 성분은
$$
C = p(0) - p(\pi) = 0.72 - 0.28 = 0.44,\qquad
S = p(\pi/2) - p(3\pi/2) = 0.88 - 0.12 = 0.76.
$$
$C>0, S>0$이므로 제1사분면이며 감긴 위상은
$$
\hat\phi = \operatorname{atan2}(0.76, 0.44) \simeq 1.046\,\mathrm{rad}\;(59.9^\circ \simeq \pi/3).
$$
(b) 네 확률의 평균이 진동 중심이므로 $p_{\mathrm{off}}=(0.72+0.28+0.88+0.12)/4 = 0.50$이다. $C^2+S^2=(2A)^2$이므로
$$
V = 2A = \sqrt{0.44^2 + 0.76^2} = \sqrt{0.1936 + 0.5776} = \sqrt{0.7712} \simeq 0.878,\qquad
A \simeq 0.439.
$$
(c) 확정할 수 없다. $\cos$과 $\sin$이 주기 $2\pi$이므로 $\hat\phi$와 $\hat\phi+2\pi$는 완전히 같은 네 확률을 만든다. 절대 위상을 알려면 대기 시간 $\tau$를 여러 값으로 바꾸어 연속 추적해야 한다.

**문제 2 풀이.**
(a) $t=T_1=2.0\,\mathrm{ms}$이므로 $P_\uparrow(2.0\,\mathrm{ms}) = 1\cdot e^{-2.0/2.0} = e^{-1} \simeq 0.368$($36.8\%$)다. $T_1$은 에너지 이완 수명일 뿐, 에너지 교환 없이 위상만 흐리는 순수 탈위상($T_\varphi$)과 시행 간 저주파 주파수 흔들림($\sigma_f$)의 크기를 알려 주지 못하므로 $T_2^*$를 구하려면 별도의 Ramsey 실험이 필요하다.
(b) $\sigma_f = 0.08\,\mathrm{MHz}$를 가우시안 공식에 대입하면
$$
T_2^* = \frac{1}{\sqrt 2\,\pi\sigma_f} = \frac{1}{\sqrt 2\,\pi(0.08\,\mathrm{MHz})} \simeq 2.81\,\mu\mathrm s.
$$
$\tau=5.0\,\mu\mathrm s$에서의 포락선은 $e^{-(\tau/T_2^*)^2} = e^{-(5.0/2.813)^2} = e^{-3.158} \simeq 0.0425$, 즉 초기 대비의 약 $4.3\%$로 줄어든다.

**문제 3 풀이.**
(a) 단일 큐비트($d=2$)에서
$$
r_C = \frac{1-p}{2} = \frac{1-0.9968}{2} = 0.0016\;(0.16\%),\qquad
F_C = 1 - r_C = 0.9984\;(99.84\%).
$$
(b) $p^{100} = (0.9968)^{100} \simeq 0.7258$이다.
- $A=0.45$ 소자: $P(100) = 0.50 + 0.45(0.7258) \simeq 0.827$.
- $A=0.30$ 소자: $P(100) = 0.50 + 0.30(0.7258) \simeq 0.718$.
$A=0.30$ 소자의 생존 확률이 더 낮아 보이지만, 이는 준비·판독 대비($A$)가 낮아서 전체 곡선이 아래로 내려간 것뿐이다. $\ln[P(m)-B] = \ln A + m\ln p$의 기울기 $\ln p$가 같으므로 두 소자의 게이트당 평균 오차율 $r_C$는 동일하다.

**문제 4 풀이.**
$t_c=10\,\mu\mathrm{eV}$이므로 $8t_c^2 = 800\,(\mu\mathrm{eV})^2$다.
- **$\varepsilon_2 = -50\,\mu\mathrm{eV}$:**
  (a) $\Delta E_S = \sqrt{(-50)^2 + 800} = \sqrt{3300} \simeq 57.45\,\mu\mathrm{eV}$.
  (b) $J(-50) = (-50 + 57.446)/2 \simeq 3.723\,\mu\mathrm{eV}$, 점근식 $2t_c^2/\lvert\varepsilon_2\rvert = 200/50 = 4.000\,\mu\mathrm{eV}$(오차 약 $7.4\%$).
  (c) $\cos\theta = -50/57.446 \simeq -0.8704 \implies \theta \simeq 150.5^\circ$, $P_{(1,1)} = \frac{1}{2}(1 - (-0.8704)) \simeq 93.52\%$.
- **$\varepsilon_2 = -500\,\mu\mathrm{eV}$:**
  (a) $\Delta E_S = \sqrt{(-500)^2 + 800} = \sqrt{250800} \simeq 500.80\,\mu\mathrm{eV}$.
  (b) $J(-500) = (-500 + 500.799)/2 \simeq 0.400\,\mu\mathrm{eV}$, 점근식 $200/500 = 0.400\,\mu\mathrm{eV}$(매우 정확히 일치).
  (c) $\cos\theta = -500/500.799 \simeq -0.9984 \implies \theta \simeq 176.8^\circ$, $P_{(1,1)} \simeq 99.92\%$.

**문제 5 풀이.**
(a) $J/\hbar = 2\pi(J/h) = 2\pi\times 8.0\,\mathrm{MHz}$이다. SWAP 조건 $\theta = (J/\hbar)t_{\mathrm{SWAP}} = \pi$에서
$$
t_{\mathrm{SWAP}} = \frac{\pi}{2\pi(J/h)} = \frac{1}{2(J/h)} = \frac{1}{2\times 8.0\times 10^{-3}\,\mathrm{ns}^{-1}} = 62.5\,\mathrm{ns}.
$$
$\sqrt{\mathrm{SWAP}}$($\theta=\pi/2$)은 절반인 $t_{\sqrt{\mathrm{SWAP}}} = 31.25\,\mathrm{ns}$다.
(b) $\Delta E_Z/J = 80/8.0 = 10$이므로 최대 flip-flop 확률은
$$
P_{\max} = \frac{J^2}{J^2+\Delta E_Z^2} = \frac{1}{1+10^2} = \frac{1}{101} \simeq 0.00990\;(0.99\%).
$$
인구수 교환이 $1\%$ 미만으로 억제되어 CPhase 동작에 유리하다.

**문제 6 풀이.**
(a) Q1 상태에 따른 Q2 누적 위상의 차이는
$$
\Delta\phi = 1.94 - (-1.20) = 3.14\,\mathrm{rad} \simeq \pi\,\mathrm{rad}.
$$
얽힘 위상 크기가 $\pi$이므로 CZ 게이트 조건을 만족한다.
(b) Q1이 $|0\rangle$일 때 Q2에 남은 여분 위상이 $-1.20\,\mathrm{rad}$(즉 $R_{2z}(-1.20)$)이므로, 이를 정확히 상쇄해 Q1 $=|0\rangle$일 때의 위상 변화를 $0$으로 만들려면 Q2에 **$+1.20\,\mathrm{rad}$의 가상 $Z$ 보정**($R_{2z}(+1.20)$, 즉 후속 Q2 마이크로파 펄스 위상을 $-1.20\,\mathrm{rad}$ 이동)을 적용한다.

**문제 7 풀이.**
(a) 측정값을 충실도 공식에 대입하면
$$
F_{\Phi^+} = \frac{1 + \langle X\otimes X\rangle - \langle Y\otimes Y\rangle + \langle Z\otimes Z\rangle}{4}
= \frac{1 + 0.86 - (-0.84) + 0.92}{4}
= \frac{3.62}{4} = 0.905\;(90.5\%).
$$
(b) 고전적 혼합 $\rho_{\mathrm{mix}} = \frac{1}{2}|00\rangle\langle 00|+\frac{1}{2}|11\rangle\langle 11|$은 $\langle Z\otimes Z\rangle=+1$, $\langle X\otimes X\rangle=0$, $\langle Y\otimes Y\rangle=0$이므로
$$
F_{\Phi^+}(\rho_{\mathrm{mix}}) = \frac{1 + 0 - 0 + 1}{4} = 0.50\;(50\%).
$$
모든 분리 가능한(얽히지 않은) 2큐비트 상태는 임의의 최대 얽힘 Bell 상태에 대한 충실도가 $0.50$을 넘을 수 없다. 따라서 $F_{\Phi^+}=90.5\% > 50\%$은 두 스핀 사이에 진정한 양자 얽힘이 생성되었음을 입증하는 충분조건이 된다.

~~~{=latex}
\Needspace{58mm}
~~~

## 참고문헌

1. E. Magesan, J. M. Gambetta, and J. Emerson, “Scalable and robust randomized benchmarking of quantum processes,” *Phys. Rev. Lett.* **106**, 180504 (2011). [DOI](https://doi.org/10.1103/PhysRevLett.106.180504)
2. G. Burkard et al., “Semiconductor spin qubits,” *Rev. Mod. Phys.* **95**, 025003 (2023). [DOI](https://doi.org/10.1103/RevModPhys.95.025003)
3. J. R. Petta et al., “Coherent manipulation of coupled electron spins in semiconductor quantum dots,” *Science* **309**, 2180–2184 (2005). [DOI](https://doi.org/10.1126/science.1116955)
4. M. Veldhorst et al., “An addressable quantum dot qubit with fault-tolerant control-fidelity,” *Nat. Nanotechnol.* **9**, 981–985 (2014). [DOI](https://doi.org/10.1038/nnano.2014.216)
5. T. F. Watson et al., “A programmable two-qubit quantum processor in silicon,” *Nature* **555**, 633–637 (2018). [DOI](https://doi.org/10.1038/nature25766)
6. M. De Smet, Y. Matsumoto et al., “High-fidelity single-spin shuttling in silicon,” *Nat. Nanotechnol.* **20**, 866–872 (2025). [DOI](https://doi.org/10.1038/s41565-025-01920-5)
