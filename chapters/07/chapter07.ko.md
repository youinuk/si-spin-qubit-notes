---
title: "두 밸리와 계면 결합"
lang: ko-KR
footer: "실리콘 양자점과 스핀 큐비트  /  7장"
---

# 7장. 두 밸리와 계면 결합

실리콘 양자점(quantum dot)에 전자 하나를 가두고 가장 낮은 두 밸리 상태의 에너지 간격을 측정한다고 하자. 게이트 전압을 조절해 양자점을 옆으로 수십 나노미터 옮긴 뒤 다시 측정하면, 두 준위 사이의 간격이 크게 달라질 수 있다. 전자 수도 그대로이고 같은 실리콘 양자우물 안에서 옮겼을 뿐인데, 무엇이 달라졌을까? 이 질문에 답하려면 먼저 **같은 자리에 갇혀 있는 전자 하나가 왜 두 가지 밸리 상태를 기저로 삼을 수 있는지**부터 분명히 짚어야 한다.

본문에서 사용하는 기호, 기저 순서, 단위 환산은 [부록 B](../../appendices/B/appendixB.ko.md)에 모았다.

## 7.1 벌크의 여섯 밸리에서 양자우물의 두 밸리로 {#sec-valley-selection}

1부 1장에서 다룬 이중 양자점에서는 전자가 왼쪽 양자점에 있는지 오른쪽 양자점에 있는지라는 **실공간 위치**로 2준위계를 만들었다. 밸리(valley)는 이와 성격이 완전히 다르다. **밸리는 실공간에 나란히 놓인 좌·우 양자점 위치가 아니라, 같은 자리에 갇힌 전자가 갖는 서로 다른 결정 운동량 근처에서 온 상태다.** 결정 운동량은 $\hbar\mathbf k$로 쓰며, 아래에서 쓰는 $k_0$ 자체는 파동벡터의 크기다.

결정 속 전자의 상태에는 **파동벡터** $\mathbf k$라는 이름표를 붙인다. 평면파 $e^{ik_z z}$를 떠올리면 된다. $z$ 방향으로 같은 거리를 이동할 때 $|k_z|$가 클수록 위상이 더 빠르게 변하고, $k_z$의 부호가 바뀌면 위상이 진행하는 방향이 반대가 된다. 벌크 실리콘(Si)에서 전도대 에너지를 이 3차원 파동벡터 $\mathbf k$의 함수로 그리면, 브릴루앙 영역 안의 $\pm k_x, \pm k_y, \pm k_z$ 축 위에 에너지가 똑같이 낮은 여섯 곳의 골짜기가 생긴다. 골짜기 바닥 주변의 상태 묶음을 **밸리**라고 부른다. 그림 7.1 왼쪽의 여섯 점이 벌크 실리콘의 여섯 밸리 바닥이다.

이제 SiGe 합금 위에 얇은 Si 층을 쌓고 그 위를 다시 SiGe로 덮은 `(001)` 양자우물(quantum well) 구조를 생각하자. 층을 쌓아 올린 수직 방향 `[001]`을 $z$축으로 잡는다. 전자가 얇은 Si 층 안에 수직으로 갇히면 양자 구속 에너지가 더해진다. 무한 퍼텐셜 우물로 근사하면, 우물 폭이 $L_z$일 때 바닥 구속 에너지는 수직 방향 유효질량 $m_z^*$에 반비례한다.

$$
E_{\mathrm{conf}} \simeq \frac{\hbar^2 \pi^2}{2 m_z^* L_z^2}.
$$

![**그림 7.1.** 왼쪽은 벌크 Si의 전도대 최솟값을 나타낸 파동벡터 공간 도식이다. 오른쪽은 (001) Si/SiGe 양자우물에서 수직 구속과 변형으로 저에너지 $\pm z$ 쌍이 먼저 분리된 뒤, 계면의 밸리 간 결합으로 두 고유준위 $|g\rangle, |e\rangle$가 갈라지는($E_{\mathrm{VS}}$, $\mu\mathrm{eV}$ 규모) 두 단계를 보여 준다. 에너지 간격은 개념적으로 그렸다.](figures/valley-selection.png){#fig-valley-selection}

실리콘 전도대 밸리의 등에너지면은 길쭉한 타원체 모양이어서, 밸리 축 방향의 유효질량(종방향 유효질량 $m_l^* \approx 0.92\,m_0$)이 수직인 평면 방향의 유효질량(횡방향 유효질량 $m_t^* \approx 0.19\,m_0$)보다 약 5배 무겁다.

따라서 $z$축 방향으로 갇힐 때 수직 유효질량이 큰 **$\pm z$ 밸리 쌍**은 구속에 따른 에너지 상승이 작고, 수직 유효질량이 가벼운 $\pm x, \pm y$ 네 밸리는 에너지가 크게 올라간다. 여기에 더해 SiGe 기판 위에 격자 상수가 작은 Si 층을 성장시키면 Si 층이 평면 방향으로 늘어나는 **인장 변형(tensile strain)**이 걸리며, 이 변형 효과 역시 $\pm z$ 두 밸리의 에너지를 나머지 네 밸리보다 훨씬 낮춘다.

그림 7.1 오른쪽을 왼쪽에서 오른쪽으로 따라가면 두 단계가 명확히 구별된다.

1. **6개에서 2개로 축소(밸리 그룹의 분리):** 수직 구속과 인장 변형이 여섯 밸리 중 낮은 $\pm z$ 쌍만 골라낸다. 여기까지는 어느 두 밸리를 남겨서 저에너지 모형을 세울지 정하는 단계다.
2. **남은 두 밸리의 결합과 준위 간격:** 양자우물 계면의 급격한 퍼텐셜이 $+z$와 $-z$ 두 상태를 섞어 낮은 바닥 준위 $|g\rangle$와 높은 들뜬 준위 $|e\rangle$를 만든다. **이 마지막 두 고유준위 사이의 에너지 차이**가 바로 **밸리 준위 간격(valley splitting, $E_{\mathrm{VS}}$)**이다. [1, 2]

**예제 7.1 (구속 에너지에 의한 6밸리 → 2밸리 분리 크기 어림하기).** 두께 $L_z = 8\,\mathrm{nm}$인 Si 양자우물을 무한 퍼텐셜 우물로 근사해 $\pm z$ 밸리($m_z^* = m_l^* = 0.92\,m_0$)와 $\pm x, \pm y$ 밸리($m_z^* = m_t^* = 0.19\,m_0$)의 바닥 구속 에너지를 비교해 보자.

- $\hbar \simeq 1.055\times 10^{-34}\,\mathrm{J\cdot s}$, $m_0 \simeq 9.109\times 10^{-31}\,\mathrm{kg}$, $1\,\mathrm{eV} \simeq 1.602\times 10^{-19}\,\mathrm{J}$을 대입하면:
$$
E_{\mathrm{conf}}(\pm z) = \frac{\hbar^2 \pi^2}{2(0.92\,m_0)(8\times 10^{-9}\,\mathrm{m})^2} \simeq 6.39\,\mathrm{meV},
$$
$$
E_{\mathrm{conf}}(\pm x, \pm y) = \frac{\hbar^2 \pi^2}{2(0.19\,m_0)(8\times 10^{-9}\,\mathrm{m})^2} \simeq 30.92\,\mathrm{meV}.
$$
- 이 예에서는 수직 구속만으로 두 밸리 그룹이 약 $24.5\,\mathrm{meV}$ 떨어진다. 실제 양자우물에서는 유한한 장벽과 인장 변형도 간격에 영향을 준다.
- 남은 두 밸리의 준위 간격은 훨씬 작은 척도다. 예를 들어 7.7절의 Volmer 소자에서 보고한 범위는 $1.5\text{--}200\,\mu\mathrm{eV}$다. 여기서 $100\,\mu\mathrm{eV}=0.100\,\mathrm{meV}$를 골라 비교하면, 앞서 계산한 수직 구속에 의한 간격은 약 245배다. 관심 에너지가 높은 밸리와 다른 궤도 상태에 접근하기에 충분히 작을 때, 낮은 두 밸리만 남긴 모형을 쓸 수 있다. [3]

## 7.2 상태 벡터와 실공간 파동함수 {#sec-valley-wavefunctions}

양자점의 중심 위치를 $X$로, 전자의 공간 좌표를 $\mathbf r = (x, y, z)$로 쓰자. 추상적인 상태 벡터(켓) $|\pm z; X\rangle$를 실공간 위치 좌표 $\mathbf r$에 투영해 읽은 것이 바로 파동함수 $\psi_\pm(\mathbf r; X)$다.

$$
\psi_\pm(\mathbf r;X)=\langle\mathbf r\mid\pm z;X\rangle .
$$

켓 안의 $\pm z$는 밸리 이름이고, 세미콜론 뒤의 $X$는 양자점 자체가 소자 안 어느 위치에 놓여 있는지를 표시한다. 중심 $X$를 한곳에 고정해 두고 $+z$ 상태를 단순히 $|\psi_+\rangle$라 부르면 익숙한 표기 $\psi_+(\mathbf r) = \langle \mathbf r \mid \psi_+ \rangle$와 완전히 같은 뜻이다. **$\mathbf r$을 바꾸면 같은 양자점 안에서 전자를 찾는 자리가 바뀌고, $X$를 바꾸면 양자점 퍼텐셜 우물 자체가 옆으로 이동한다.**

Losert 등(2024)의 유효질량(effective-mass) 접근에서, 각 위치 $X$의 두 bare-valley 파동함수는 서로 다른 세 길이 척도의 곱으로 근사한다. 서로 다른 세 인자가 포락선 척도와 원자 척도를 함께 담는다. [1]

$$
\psi_\pm(\mathbf r;X)\simeq
F_X(\mathbf r)\,e^{\pm ik_0z}\,u_\pm(\mathbf r).
$$

| 파동함수의 성분 | 대표 길이 척도 | 물리적 의미 |
|---|---|---|
| 포락선 함수(envelope function) $F_X(\mathbf r)$ | 수~수십 nm | 외부 게이트 전압과 양자우물이 만드는 완만한 구속 분포다. 양자점을 옆으로 옮기면 이 분포의 중심 $X$가 함께 이동한다. |
| 밸리 평면파 $e^{\pm ik_0z}$ | $2\pi/k_0 \approx 0.64\,\mathrm{nm}$ | 두 밸리 바닥의 파동벡터 $\pm k_0 \hat z$ ($k_0 \approx 0.85 \times 2\pi/a_0$)가 만드는 빠른 진동이다. 높이 $z$가 커질 때 두 밸리의 위상은 서로 반대 방향으로 돌아간다. |
| 주기적 블로흐(Bloch) 함수 $u_\pm(\mathbf r)$ | 격자 상수 $a_0 \approx 0.543\,\mathrm{nm}$ | 실리콘 결정의 원자 배열을 따라 단위셀마다 똑같이 반복되는($u_\pm(\mathbf r + \mathbf R) = u_\pm(\mathbf r)$) 미시적 인자다. $\mathbf R$은 결정의 격자 평행이동 벡터다. |

![**그림 7.2.** 유효질량 근사(effective-mass approximation) 파동함수 $\psi_\pm(z; X) \simeq F_X(z) e^{\pm ik_0 z} u_\pm(z)$를 이루는 세 길이 척도의 비교. (a) 폭 $8\,\mathrm{nm}$ 양자우물 안의 완만한 포락선 $F_X(z)$, (b) 평면파 인자의 실수부 $\cos(k_0 z)$와 격자 주기로 반복되는 예시 함수 $u(z)$, (c) 이 예시의 세 인자를 곱한 파동함수 실수부. 완만한 포락선 안에 원자 간격 척도의 빠른 진동이 여러 번 들어간다.](figures/wavefunction-scales.png){#fig-wavefunction-scales}

그림 7.2가 보여 주듯, 양자점의 포락선 $F_X$는 여러 단위셀에 걸쳐 서서히 변하는 반면, 평면파 $e^{\pm ik_0 z}$와 주기적 블로흐 부분 $u_\pm$는 원자 간격 수준에서 매우 빠르게 진동한다. 여기서 **단위셀(unit cell)**는 결정에서 반복되는 원자 배열을 기술하는 기본 공간 단위다. 한 단위셀 안에서는 $u_\pm(\mathbf r)$가 위치에 따라 달라지지만, 이웃 단위셀의 대응하는 위치로 평행이동하면 똑같은 값을 갖는다.

### '고정된 bare-valley 기저'는 정확히 무엇을 뜻하는가?

스핀을 떠올리면 바로 이해된다. 외부 자기장 $\mathbf B(X)$의 방향이 위치마다 기울어지더라도, 우리는 매번 좌표축을 바꾸는 대신 처음에 정해 둔 고정 $z$축 스핀 기저 $\{|\uparrow_z\rangle, |\downarrow_z\rangle\}$를 유지한 채 해밀토니안을 $2\times 2$ 행렬로 쓰고 대각화해 고유상태를 찾을 수 있다.

밸리에서도 똑같은 전략을 쓴다.

- **Bare-valley 기저 $\{|+z\rangle, |-z\rangle\}$:** 양자우물 계면의 급격한 퍼텐셜이나 합금 무질서에 의해 두 밸리가 서로 섞이기 전의 벌크 전도대 최솟값 $+k_0\hat z$와 $-k_0\hat z$를 각각 중심으로 하는 상태다. 양자점에 갇혀 있으므로 각 성분은 그 중심 주변의 파동벡터에도 걸쳐 있다.
- **'고정된(fixed)'의 의미:** 양자점이 실공간 위치 $X$를 따라 이동하면 계면 환경이 바뀌면서 해밀토니안도 계속 변한다. 이때 매 위치 $X$마다 해밀토니안을 새로 대각화한 순간 고유기저 $\{|e(X)\rangle, |g(X)\rangle\}$로 기저 축을 갈아타지 않고, **처음에 정의한 $|+z\rangle, |-z\rangle$라는 내부 밸리 이름과 위상 기준을 전 구간에서 그대로 유지**한다는 뜻이다.

양자점이 이동할 때 두 밸리가 공유하는 포락선 $F_X(\mathbf r)$은 양자점 중심 $X$를 따라 움직인다. 그 공통 포락선 안에서 내부 밸리 기저 $\{|+z\rangle, |-z\rangle\}$를 고정해 두면, 위치에 따른 계면 환경의 변화가 공통 에너지를 뺀 밸리 모형에서 $2\times 2$ 행렬의 복소 비대각 원소 $\Delta_{\mathrm{int}}(X)$ 하나로 깔끔하게 모인다.

## 7.3 고정 기저에 쓴 두 준위 해밀토니안 {#sec-valley-hamiltonian}

고정 bare-valley 기저를 $(|+z\rangle, |-z\rangle)$ 순서로 놓자. 이 기저에서 $2\times 2$ 밸리 해밀토니안 행렬을 채우려면 두 가지가 필요하다. 첫째, 전자를 순수 $+z$ 또는 $-z$ 상태로 준비했을 때의 에너지 평균값(대각 원소)이다. 둘째, 계면 퍼텐셜이 두 상태를 얼마나 섞어 주는가(비대각 원소)다.

**왜 두 대각 원소는 서로 같은가?** 스핀과 자기장의 궤도 효과를 생략한 모형에서 시간 반전(time reversal)은 위치 파동함수의 복소켤레를 취하는 연산이다. 이렇게 하면 $e^{+ik_0z}$가 $e^{-ik_0z}$로 바뀐다. 공통 포락선을 실수로 잡고 블로흐 인자의 위상을 $u_- = u_+^*$가 되도록 고르면, 전체 파동함수도 $\psi_- = \psi_+^*$가 된다. 여기서 시간 반전은 두 상태의 관계를 말한다. 전자가 시간이 흐르면서 한 밸리에서 다른 밸리로 저절로 옮겨 간다는 뜻은 아니다.

양자우물과 계면을 실수 전기적 퍼텐셜로 기술하면, 시간 반전으로 짝이 된 두 상태의 에너지 기댓값이 같다. 복소켤레를 취한 상태의 에너지 기댓값은 원래 기댓값의 켤레이고, 에너지 기댓값은 실수이기 때문이다. 이 공통값을 $E_0(X)=\langle +z|H|+z\rangle=\langle -z|H|-z\rangle$라 쓰자.

그러면 전체 밸리 해밀토니안 $H_v^{\mathrm{total}}(X)$는 다음과 같이 **공통 에너지 대각 행렬 $E_0(X) I$에 순수 결합 행렬 $H_v^{\mathrm{bare}}(X)$를 더한 형태**로 쓰인다.

$$
H_v^{\mathrm{total}}(X)
= \begin{pmatrix} E_0(X) & \Delta_{\mathrm{int}}(X) \\ \Delta_{\mathrm{int}}^*(X) & E_0(X) \end{pmatrix}
= E_0(X)\begin{pmatrix} 1 & 0 \\ 0 & 1 \end{pmatrix}
+ \begin{pmatrix} 0 & \Delta_{\mathrm{int}}(X) \\ \Delta_{\mathrm{int}}^*(X) & 0 \end{pmatrix}.
$$

여기서 공통 에너지 항 $E_0(X) I$를 빼고 남은 행렬을 고정 bare-valley 기저의 밸리 해밀토니안 $H_v^{\mathrm{bare}}(X)$ (줄여서 $H_v(X)$)라 부른다.

$$
H_v^{\mathrm{bare}}(X) =
\begin{pmatrix}
0 & \Delta_{\mathrm{int}}(X)\\
\Delta_{\mathrm{int}}^*(X) & 0
\end{pmatrix}.
$$

**자주 생기는 의문: 'bare-valley'는 결합 전 상태인데, 왜 $H_v^{\mathrm{bare}}$ 안에 결합항 $\Delta_{\mathrm{int}}$가 들어 있는가?**
이름 때문에 생기는 아주 자연스러운 혼동이다. $H_v^{\mathrm{bare}}$는 "결합이 없는 해밀토니안"이 아니라, **"실제 계면 결합이 포함된 물리적 해밀토니안을, 아직 섞이기 전의 순수한 bare-valley 기저 $\{|+z\rangle, |-z\rangle\}$에서 관찰하여 기록한 행렬"**이라는 뜻이다. 기저 축 자체가 섞이기 전 상태이므로, 계면이 두 상태를 섞어 주는 물리적 작용이 행렬의 비대각 성분 $\Delta_{\mathrm{int}}(X)$에 그대로 드러난다. 위쪽 오른쪽 원소 $\Delta_{\mathrm{int}}(X)$의 아래첨자 `int`는 **밸리 간(intervalley)**의 약자이며, 아래쪽 왼쪽은 해밀토니안의 에르미트성($H^\dagger = H$) 때문에 복소켤레 $\Delta_{\mathrm{int}}^*(X)$가 된다.

**왜 공통 에너지 $E_0(X) I$를 빼도 되는가?** 단위행렬 $I$에 비례하는 항은 두 준위의 에너지를 똑같은 양만큼 위로 올리거나 아래로 내릴 뿐이다. 따라서 두 고유상태 사이의 에너지 간격 $E_{\mathrm{VS}}$를 전혀 바꾸지 않는다. 또한 고립된 2준위 밸리 계가 정해진 경로를 따라 시간 진화할 때도, 공통 에너지 $E_0(X(t))I$는 두 상태 진폭에 똑같은 전역 위상 $\exp(-\frac{i}{\hbar}\int E_0\,dt)$만 곱하므로 점유 확률이나 두 상태 사이의 상대위상에 아무런 영향을 주지 않는다.

이제 이 $2\times 2$ 행렬을 밸리 공간의 파울리 행렬 $\tau_x = \begin{pmatrix}0&1\\1&0\end{pmatrix}$, $\tau_y = \begin{pmatrix}0&-i\\i&0\end{pmatrix}$로 전개해 보자. $\Delta_{\mathrm{int}} = a + ib$라 하면 위쪽 오른쪽 원소가 $a + ib$, 아래쪽 왼쪽 원소가 $a - ib$가 되어야 한다. $\tau_y$의 위쪽 오른쪽 원소가 $-i$이므로, $-b\tau_y$를 더해야 위쪽 오른쪽이 $+ib$가 된다.

$$
H_v^{\mathrm{bare}}(X)
= \operatorname{Re}\Delta_{\mathrm{int}}(X)\,\tau_x
- \operatorname{Im}\Delta_{\mathrm{int}}(X)\,\tau_y .
$$

> **부호 규약 주의:** 일부 문헌에서는 복소 결합 $\Delta$를 아래쪽 왼쪽 원소($\langle -z|H|+z\rangle$)로 정의하거나 $\tau_y$의 부호 규약을 다르게 잡아 $H_v = \operatorname{Re}\Delta\,\tau_x + \operatorname{Im}\Delta\,\tau_y$ (또는 $\Delta_x \tau_x + \Delta_y \tau_y$)로 적기도 한다. Künne 등(2024)의 SpinBus 해밀토니안은 후자의 표기를 쓴다. 고유에너지와 전이 확률을 비교하려면 기저와 계수의 규약을 함께 확인하면 된다. [6]

**예제 7.2 (구체적 숫자로 $H_v^{\mathrm{total}}$과 파울리 전개 확인하기).** 어떤 양자점 위치 $X$에서 공통 에너지가 $E_0 = 1200\,\mu\mathrm{eV}$이고 밸리 간 결합이 $\Delta_{\mathrm{int}} = (30 + 40i)\,\mu\mathrm{eV}$라고 하자.

1. 전체 해밀토니안 행렬은 다음과 같다.
$$
H_v^{\mathrm{total}} = \begin{pmatrix} 1200 & 30+40i \\ 30-40i & 1200 \end{pmatrix}\,\mu\mathrm{eV}
= \left(1200\,I + \begin{pmatrix} 0 & 30+40i \\ 30-40i & 0 \end{pmatrix}\right)\,\mu\mathrm{eV}.
$$
2. 공통 에너지를 뺀 $H_v^{\mathrm{bare}}$를 파울리 행렬로 쓰면 $\operatorname{Re}\Delta_{\mathrm{int}} = 30\,\mu\mathrm{eV}$, $\operatorname{Im}\Delta_{\mathrm{int}} = 40\,\mu\mathrm{eV}$이므로:
$$
\begin{aligned}
H_v^{\mathrm{bare}} &= (30\,\tau_x - 40\,\tau_y)\,\mu\mathrm{eV}\\
&= \left(\begin{pmatrix} 0 & 30 \\ 30 & 0 \end{pmatrix} - \begin{pmatrix} 0 & -40i \\ 40i & 0 \end{pmatrix}\right)\,\mu\mathrm{eV}\\
&= \begin{pmatrix} 0 & 30+40i \\ 30-40i & 0 \end{pmatrix}\,\mu\mathrm{eV}.
\end{aligned}
$$
부호가 정확히 일치하고 $(H_v^{\mathrm{bare}})^\dagger = H_v^{\mathrm{bare}}$(에르미트 행렬)임을 바로 확인할 수 있다.

## 7.4 계면 퍼텐셜은 어떻게 두 밸리를 섞는가 {#sec-intervalley-integral}

이제 비대각 행렬원소 $\Delta_{\mathrm{int}}(X) = \langle +z; X \mid U \mid -z; X \rangle$가 물리적으로 어디서 오는지 들여다보자. 미시적 계면·양자우물 구속 퍼텐셜 $U_{\mathrm{micro}}(\mathbf r)$를 사이에 두고 두 bare-valley 파동함수를 겹쳐 적분하면 다음과 같다.

$$
\Delta_{\mathrm{int}}(X)
= \int d^3r\; \psi_+^*(\mathbf r; X)\, U_{\mathrm{micro}}(\mathbf r)\, \psi_-(\mathbf r; X).
$$

여기에 7.2절의 파동함수 $\psi_\pm(\mathbf r; X) \simeq F_X(\mathbf r)\,e^{\pm ik_0 z}\,u_\pm(\mathbf r)$를 대입해 보자. $\psi_+^*$에는 복소켤레가 붙으므로 $e^{+ik_0 z}$가 $e^{-ik_0 z}$가 되고, $\psi_-$의 $e^{-ik_0 z}$와 곱해져 **높이 $z$에 따른 빠른 복소 위상 인자 $e^{-2ik_0 z}$**가 만들어진다.

$$
\Delta_{\mathrm{int}}(X)
\simeq \int d^3r\; e^{-2ik_0 z}\,\bigl[u_+^*(\mathbf r) u_-(\mathbf r)\bigr]\, U_{\mathrm{micro}}(\mathbf r)\, |F_X(\mathbf r)|^2.
$$

**적분에서 주기적 블로흐 함수 $u_\pm(\mathbf r)$는 어디로 갔는가?**
위 식의 $u_+^*u_-$는 결정 격자의 주기를 가진다. 미시적 계산에서는 선택한 결정 모형에 따라 이런 원자 규모의 정보를 처리하는 방식이 달라진다. Losert 등(2024)의 간략한 유효질량 모형에서는 이 곱을 명시적으로 쓰지 않고, 국소 Si/Ge 조성을 반영한 유효 양자우물 퍼텐셜 $U_{\mathrm{qw}}(\mathbf r)$로 다음 적분을 계산한다. [1]

$$
\Delta_{\mathrm{int}}(X) \simeq \int d^3r\; e^{-2ik_0 z}\, U_{\mathrm{qw}}(\mathbf r)\, |F_X(\mathbf r)|^2.
$$

이 적분식 속 세 인자의 역할을 각각 구분해 두면 셔틀링 물리가 한눈에 들어온다.

- $|F_X(\mathbf r)|^2$: 양자점이 중심 $X$에 있을 때, 전자가 어느 수평 위치와 어느 원자층에 얼마나 머무르는지를 정하는 **양의 확률 가중치**다.
- $U_{\mathrm{qw}}(\mathbf r)$: Si 양자우물과 SiGe 장벽 계면의 날카로운 퍼텐셜 장벽(및 Ge 원자 분포)을 담는다. 만약 퍼텐셜이 원자 간격보다 훨씬 완만하게 변한다면 빠른 진동 $e^{-2ik_0 z}$ 때문에 적분이 거의 0으로 상쇄된다. 급격한 계면이나 원자 규모의 조성 변화는 큰 파동벡터 차이 $2k_0$에 해당하는 성분을 공급하므로 결합 $\Delta_{\mathrm{int}}$가 생긴다.
- $e^{-2ik_0 z}$: $+z$와 $-z$ 두 밸리 사이의 큰 파동벡터 차이($2k_0$)에서 온 **복소 위상 인자**다. 계면 높이 $z$가 원자층 하나만큼만 달라져도 이 위상 인자의 각도가 크게 돌아간다.

### 원자층 계단 하나가 밸리 결합을 상쇄하는 원리

그림 7.3(a)처럼 양자점 아래 Si/SiGe 계면에 높이 $h_{\mathrm{step}}$인 단일 원자층 계단(monatomic step)이 하나 있다고 하자. 실리콘 다이아몬드 격자에서 `(001)` 방향 단일 원자층 높이는 $h_{\mathrm{step}} = a_0 / 4 \approx 0.136\,\mathrm{nm}$다. 밸리 파수가 $k_0 \approx 0.85 \times (2\pi/a_0)$이므로, 계단 오른쪽 계면($z = z_L + h_{\mathrm{step}}$)에서 나오는 결합 기여는 왼쪽 계면($z = z_L$)에 비해 위상이 다음만큼 돌아간다.

$$
\Delta\phi_{\mathrm{step}} = -2k_0 h_{\mathrm{step}} \simeq -2\left(0.85\,\frac{2\pi}{a_0}\right)\left(\frac{a_0}{4}\right) = -0.85\pi \simeq -153^\circ .
$$

![**그림 7.3.** (a) 높이 $h_{\mathrm{step}} = a_0/4$인 Si/SiGe 단일 원자층 계단의 단면. 점선이 계단의 수평 위치다. (b) 폭 $s$인 가우스 포락선의 수평 확률밀도. 청록색 실선($X/s = -0.67$)에서 점선 오른쪽 음영 면적의 비율이 약 $w = 25\%$이고, 갈색 점선($X/s = 0$)에서는 $w = 50\%$다. (c) 양자점이 계단을 가로지를 때의 밸리 준위 간격 $E_{\mathrm{VS}}$. 회색 점선은 위상차 $180^\circ$의 이상적 완전 상쇄 극한, 청록색 실선은 Si 단일 원자층 계단에 해당하는 위상차($153^\circ$)를 넣은 모형으로, 계단 정중앙에서도 0이 아닌 $2.33\,\mu\mathrm{eV}$까지 약 77% 급감한다.](figures/two-terraces.png){#fig-two-terraces}

$153^\circ$는 정반대 위상($180^\circ$)에 매우 가까운 각도다! 따라서 양자점이 계단 위를 수평으로 지나가면, 왼쪽 계면이 만드는 복소 결합과 오른쪽 계면이 만드는 복소 결합이 서로 거의 반대 방향을 가리키며 **상쇄 간섭**을 일으킨다. 여기서 상쇄되는 양은 전자의 존재 확률($|F_X|^2$, 항상 양수)이 아니라, 두 밸리를 섞어 주는 **복소 행렬원소 $\Delta_{\mathrm{int}}$**다. [1, 2, 5]

**예제 7.3 (원자층 계단을 지날 때의 정량 계산 — 위상차 $180^\circ$와 $153^\circ$ 비교).** 양자점이 왼쪽 평탄 영역에 완전히 놓였을 때의 결합을 $\Delta_L = +5\,\mu\mathrm{eV}$($E_{\mathrm{VS}} = 10\,\mu\mathrm{eV}$)라 하자. 한 계면의 기여가 지배적이고 계단 양쪽 평탄면의 결합 크기는 같다고 가정한다. 포락선의 수평 확률밀도를 계단 오른쪽에 대해서만 적분한 비율을 $w$라 하면 전체 결합은 가중 합 $\Delta_{\mathrm{int}} = (1-w)\Delta_L + w\Delta_R$다.

**(A) 이상적 $180^\circ$ 극한 ($\Delta_R = -5\,\mu\mathrm{eV}$):**

| 양자점 위치 ($X/s$) | 왼쪽 비율 $1-w$ | 오른쪽 비율 $w$ | 왼쪽 기여 | 오른쪽 기여 | 합 $\Delta_{\mathrm{int}}$ | $E_{\mathrm{VS}}$ |
|----:|---:|---:|---:|---:|---:|---:|
| 멀리 왼쪽 | $100\%$ | $0\%$ | $+5.00\,\mu\mathrm{eV}$ | $0$ | $+5.00\,\mu\mathrm{eV}$ | $10.0\,\mu\mathrm{eV}$ |
| $-0.67$ | $75\%$ | $25\%$ | $+3.75\,\mu\mathrm{eV}$ | $-1.25\,\mu\mathrm{eV}$ | $+2.50\,\mu\mathrm{eV}$ | $5.0\,\mu\mathrm{eV}$ |
| $0$ (계단 정중앙) | $50\%$ | $50\%$ | $+2.50\,\mu\mathrm{eV}$ | $-2.50\,\mu\mathrm{eV}$ | $0$ | $0\,\mu\mathrm{eV}$ |

**(B) Si 단일 원자층 계단 모형 ($\Delta_R = 5\,e^{-i\cdot 153^\circ} \simeq (-4.455 - 2.270i)\,\mu\mathrm{eV}$):**

- 계단 정중앙($w = 0.50$)에서 두 복소수를 더하면 다음과 같다.

    $$
    \Delta_{\mathrm{int}} = [0.5(5.000) + 0.5(-4.455 - 2.270i)]\,\mu\mathrm{eV} \simeq (0.272 - 1.135i)\,\mu\mathrm{eV}.
    $$

- 결합 크기는 $|\Delta_{\mathrm{int}}| = \sqrt{0.272^2 + (-1.135)^2} \simeq 1.167\,\mu\mathrm{eV}$이므로, 준위 간격은 $E_{\mathrm{VS}} = 2|\Delta_{\mathrm{int}}| \simeq 2.33\,\mu\mathrm{eV}$로 평탄 구간의 $10\,\mu\mathrm{eV}$에서 약 77% 줄어든다.
- 동시에 복소 위상 $\phi_v$도 왼쪽의 $0^\circ$에서 정중앙 $-76.5^\circ$를 거쳐 오른쪽 $-153^\circ$까지 연속적으로 크게 회전한다. 즉, **이 모형에서는 단일 원자층 계단 하나를 지날 때도 결합의 크기($E_{\mathrm{VS}}$)와 위상($\phi_v$)이 동시에 크게 변한다.**

## 7.5 대각화하면 왜 간격이 두 배가 되는가 — 두 기저의 대비 {#sec-valley-splitting}

고정 bare-valley 기저의 행렬 $H_v^{\mathrm{bare}}(X)$에서 고유에너지 $E$를 구하려면 특성방정식 $\det(H_v^{\mathrm{bare}} - EI) = 0$을 푼다. 비대각 원소가 복소켤레 쌍이므로 곱은 $|\Delta_{\mathrm{int}}|^2$이다.

$$
\det\begin{pmatrix} -E & \Delta_{\mathrm{int}} \\ \Delta_{\mathrm{int}}^* & -E \end{pmatrix}
= E^2 - |\Delta_{\mathrm{int}}|^2 = 0
\quad\Longrightarrow\quad
E_\pm = \pm |\Delta_{\mathrm{int}}|.
$$

공통 에너지 $E_0(X)$를 복원해 쓰면 두 고유에너지와 밸리 준위 간격은 다음과 같다.

$$
E_e = E_0 + |\Delta_{\mathrm{int}}|,\qquad
E_g = E_0 - |\Delta_{\mathrm{int}}|,\qquad
\boxed{E_{\mathrm{VS}} = E_e - E_g = 2|\Delta_{\mathrm{int}}|.}
$$

**중요한 오개념 점검: 왜 $E_{\mathrm{VS}}$가 "두 bare-valley 상태의 에너지 차이"가 아닌가?**
종종 "$E_{\mathrm{VS}}$는 $+z$와 $-z$ 두 bare-valley의 에너지 차이"라고 잘못 답하는 경우가 있다. 7.3절에서 보았듯 섞이기 전 두 bare-valley 상태 $|+z\rangle, |-z\rangle$의 대각 에너지는 똑같이 $E_0$이므로 둘 사이의 에너지 차이는 **0**이다. 비대각 결합 $\Delta_{\mathrm{int}}$가 켜져 행렬을 대각화하면, 두 **고유상태**(섞인 상태 $|e\rangle, |g\rangle$)의 에너지가 공통 에너지 $E_0$를 기준으로 한쪽은 $+|\Delta_{\mathrm{int}}|$만큼 위로, 다른 쪽은 $-|\Delta_{\mathrm{int}}|$만큼 아래로 대칭적으로 밀려난다. 그 결과 두 고유에너지 사이의 간격이 $(+|\Delta_{\mathrm{int}}|) - (-|\Delta_{\mathrm{int}}|) = 2|\Delta_{\mathrm{int}}|$가 되는 것이다.

### 스핀 행렬 대각화와의 1:1 대응 및 두 기저의 비교

스핀에서 $x$방향 자기장 해밀토니안을 고정 $z$축 스핀 기저 $\{|\uparrow_z\rangle, |\downarrow_z\rangle\}$로 적으면 비대각에 결합 크기 $\hbar\omega/2$가 놓이고, 이를 $x$축 고유기저 $\{|+_x\rangle, |-_x\rangle\}$로 대각화하면 바로 그 값 $\pm\hbar\omega/2$가 대각선의 고유에너지로 이동한다. 밸리도 **완전히 같은 행렬 대각화**다.

$$
H_v^{\mathrm{bare}}(X) =
\begin{pmatrix}
0 & \Delta_{\mathrm{int}}(X)\\
\Delta_{\mathrm{int}}^*(X) & 0
\end{pmatrix}
\quad\xrightarrow{\text{대각화}}\quad
H_v^{\mathrm{diag}}(X) =
\begin{pmatrix}
+|\Delta_{\mathrm{int}}(X)| & 0\\
0 & -|\Delta_{\mathrm{int}}(X)|
\end{pmatrix}.
$$

두 행렬은 같은 해밀토니안의 두 표현이다. 고정 기저의 비대각 원소에 복소 결합 $\Delta_{\mathrm{int}}$가 그대로 나오고, 순간 고유기저의 대각선에는 그 크기 $|\Delta_{\mathrm{int}}|$만 남는다. 위상 정보는 기저를 바꾸는 고유벡터에 들어 있다.

결합이 0이 아닌 곳에서 $\Delta_{\mathrm{int}}(X) = |\Delta_{\mathrm{int}}(X)|e^{i\phi_v(X)}$로 쓰면, 고정 bare-valley 기저로 표현한 정규화된 순간 고유상태(바닥 상태 $|g\rangle$, 들뜬 상태 $|e\rangle$)는 다음과 같다.

$$
\begin{aligned}
|g(X)\rangle &= \frac{1}{\sqrt{2}}\left(|+z\rangle - e^{-i\phi_v(X)}|-z\rangle\right),\\
|e(X)\rangle &= \frac{1}{\sqrt{2}}\left(|+z\rangle + e^{-i\phi_v(X)}|-z\rangle\right).
\end{aligned}
$$

![**그림 7.4.** 같은 위치 $X$ ($\Delta_{\mathrm{int}} = (3 + 4i)\,\mu\mathrm{eV}$)에서 동일한 해밀토니안과 바닥 상태 $|g\rangle$를 두 기저로 표현한 비교. 왼쪽의 고정 bare-valley 기저에서는 결합이 비대각에 나타나고 $|g\rangle$의 계수에 위상 인자와 마이너스 부호 $-e^{-i\cdot 53.1^\circ}$가 들어간다. 오른쪽의 순간 고유기저에서는 해밀토니안이 대각화되어 고유에너지 $\pm 5\,\mu\mathrm{eV}$가 직접 드러나고 $|g\rangle$는 단순한 좌표 $(0,1)^T$가 된다.](figures/two-bases-comparison.png){#fig-two-bases-comparison}

두 고유상태 모두 $+z$와 $-z$ 성분의 크기가 $1/\sqrt{2}$여서, bare-valley 기저로 측정하면 어느 쪽이든 확률이 절반이다. 차이는 두 성분을 더하는 방식이다. $+z$ 계수를 기준으로 $-z$ 계수의 위상을 읽으면, 들뜬 상태에서는 $-\phi_v$, 바닥 상태에서는 $\pi-\phi_v$다. 바닥 상태의 마이너스 부호가 두 상대위상을 $\pi$만큼 벌려 준다.

**예제 7.4 ($\Delta_{\mathrm{int}} = (3 + 4i)\,\mu\mathrm{eV}$의 완전 대각화 및 행렬 검산).** 어떤 위치에서 $\Delta_{\mathrm{int}} = (3 + 4i)\,\mu\mathrm{eV}$라 하자.

1. **크기와 위상:** $|\Delta_{\mathrm{int}}| = \sqrt{3^2 + 4^2} = 5\,\mu\mathrm{eV}$이므로 $E_{\mathrm{VS}} = 2 \times 5 = 10\,\mu\mathrm{eV}$다. 위상은 $\phi_v = \arctan(4/3) \simeq 53.1^\circ$이며, $e^{i\phi_v} = \frac{3+4i}{5}$, $e^{-i\phi_v} = \frac{3-4i}{5}$다.
2. **고유벡터 구성:** 위 공식에 $e^{-i\phi_v} = \frac{3-4i}{5}$를 대입하면:
$$
|g\rangle = \frac{1}{\sqrt{2}}\begin{pmatrix} 1 \\ -\frac{3-4i}{5} \end{pmatrix},\qquad
|e\rangle = \frac{1}{\sqrt{2}}\begin{pmatrix} 1 \\ +\frac{3-4i}{5} \end{pmatrix}.
$$
3. **직접 행렬 곱으로 검산:** $H_v^{\mathrm{bare}}|g\rangle$를 계산해 보자.
$$
\frac{H_v^{\mathrm{bare}}|g\rangle}{\mu\mathrm{eV}}
= \frac{1}{\sqrt{2}} \begin{pmatrix} 0 & 3+4i \\ 3-4i & 0 \end{pmatrix}
  \begin{pmatrix} 1 \\ -\frac{3-4i}{5} \end{pmatrix}
= \frac{1}{\sqrt{2}} \begin{pmatrix} -\frac{(3+4i)(3-4i)}{5} \\ 3-4i \end{pmatrix}
= \frac{1}{\sqrt{2}} \begin{pmatrix} -5 \\ 3-4i \end{pmatrix}
= -5\,|g\rangle .
$$
정확히 고유값 $-5\,\mu\mathrm{eV}$가 나오고, 같은 방식으로 $H_v^{\mathrm{bare}}|e\rangle = (5\,\mu\mathrm{eV})\,|e\rangle$임이 확인된다.

## 7.6 준위 간격이 같은 두 위치에서 바닥 상태도 같을까? {#sec-valley-phase}

두 양자점 위치 A와 B에서 결합이 각각 $\Delta_{\mathrm{int}}(A) = 5\,\mu\mathrm{eV}$와 $\Delta_{\mathrm{int}}(B) = 5i\,\mu\mathrm{eV}$이고, 세 번째 위치 C에서는 $\Delta_{\mathrm{int}}(C) = (3 + 4i)\,\mu\mathrm{eV}$라고 하자. 그림 7.5처럼 세 점은 모두 복소평면에서 원점으로부터 거리가 $5\,\mu\mathrm{eV}$인 같은 원 위에 놓여 있으므로, 세 위치의 밸리 준위 간격은 똑같이 $E_{\mathrm{VS}} = 10\,\mu\mathrm{eV}$다.

![**그림 7.5.** 복소평면에 표시한 세 위치의 밸리 결합 A($5$), B($5i$), C($3+4i\,\mu\mathrm{eV}$). 세 화살표는 모두 반지름 $5\,\mu\mathrm{eV}$ 원 위에 놓여 준위 간격은 $10\,\mu\mathrm{eV}$로 같지만, 각도 $\phi_v$($0^\circ, 90^\circ, 53.1^\circ$)가 달라 고정 기저에서 고유벡터의 상대위상이 서로 다르다.](figures/complex-phase.png){#fig-complex-phase}

그렇다면 세 위치의 바닥 상태도 같을까? 직접 써 보면 다르다.

- 위치 A ($\phi_v = 0^\circ$): $|g(A)\rangle = \frac{1}{\sqrt{2}}\bigl(|+z\rangle - |-z\rangle\bigr)$.
- 위치 B ($\phi_v = 90^\circ$, $e^{-i\pi/2} = -i$): $|g(B)\rangle = \frac{1}{\sqrt{2}}\bigl(|+z\rangle + i|-z\rangle\bigr)$.
- 위치 C ($\phi_v = 53.1^\circ$): $|g(C)\rangle = \frac{1}{\sqrt{2}}\bigl(|+z\rangle - \tfrac{3-4i}{5}|-z\rangle\bigr)$.

**에너지 간격 $E_{\mathrm{VS}}$는 같아도, 하나의 고정 기저에서 바라본 바닥 상태의 방향(상대 위상)은 서로 다르다.** 실험에서 $E_{\mathrm{VS}} = 2|\Delta_{\mathrm{int}}|$만 측정하면 그림 7.5의 원 반지름만 알 수 있을 뿐, 화살표가 원 위 어느 각도 $\phi_v$를 가리키는지 복원할 수 없는 이유가 바로 여기에 있다. [1, 3]

### $\phi_v$의 절대값은 왜 기저와 좌표 원점에 의존하는가?

그렇다면 한 지점에서 "$\phi_v$가 정확히 $53.1^\circ$다"라는 숫자 자체에 절대적인 물리적 의미가 있을까? 그렇지 않다. 두 가지 간단한 변환으로 바로 확인할 수 있다.

1. **기저 위상 규약 변경:** 출발 기저를 정의할 때 상수 각도 $\theta$만큼 위상을 붙여 $|+z\rangle' = e^{i\theta/2}|+z\rangle$, $|-z\rangle' = e^{-i\theta/2}|-z\rangle$로 잡았다고 하자. 그러면 브라 $\langle +z|'$에 켤레 위상 $e^{-i\theta/2}$가 나오므로 새 행렬원소는 다음과 같이 바뀐다.
$$
\Delta_{\mathrm{int}}' = \langle +z|' H |-z\rangle' = e^{-i\theta}\Delta_{\mathrm{int}},
\qquad
\phi_v' = \phi_v - \theta .
$$
2. **수직 원점과 평면파 위상 기준을 함께 바꾸기.** $z_0$를 새 원점으로 잡아 $z'=z-z_0$라 쓰자. 평면파 기준도 $e^{\pm ik_0 z'}$로 다시 잡으면, 두 기저 상태에는 각각 $e^{\mp ik_0 z_0}$가 곱해진다. 따라서 $\phi_v'=\phi_v+2k_0z_0$가 된다. 기존 기저를 유지하면서 좌표 이름만 바꾸면 행렬원소는 그대로다.

이처럼 기저에 공통의 위상 규약을 적용하면 $\phi_v$에 상수가 더해진다. 두 위치의 위상차 $\delta\phi=\phi_v(B)-\phi_v(A)$에서는 그 상수가 상쇄된다($2\pi$를 법으로 비교). 결합이 0이 아닌 구간에서 위상을 연속적으로 따라가면 $\dot\phi_v$도 그대로다. 아래 예제에서는 변화가 급격한 극한을 가정해 두 끝점의 위상차로 투영 확률을 구할 수 있다. 유한한 시간에 걸친 셔틀링에서는 중간의 준위 간격, 위상 변화, 이동 속도까지 필요하다. 위치마다 기저 위상을 다시 정할 때 기저의 시간 변화가 해밀토니안에 어떻게 들어가는지는 9장에서 다룬다.

복소평면의 원점 $(0, 0)$에서는 결합의 실수부와 허수부가 모두 0이어서 $E_{\mathrm{VS}} = 0$이 된다. 이 점에서는 각도 $\phi_v$가 정의되지 않고 바닥·들뜬 상태의 순서도 갈리지 않는다. **복소평면 원점은 실공간의 출발점($X=0$)이 아니라, 소자 안 어느 위치에서 우연히 $\operatorname{Re}\Delta_{\mathrm{int}} = 0$과 $\operatorname{Im}\Delta_{\mathrm{int}} = 0$이 동시에 만족되는 상태**를 가리킨다.

**예제 7.5 (A와 B 바닥 상태의 내적 및 기저 위상 불변성 확인).** 7.6절의 A($\Delta = 5\,\mu\mathrm{eV}$, $\phi_v = 0^\circ$)에서 바닥 상태 $|g(A)\rangle$를 준비한 뒤, B($\Delta = 5i\,\mu\mathrm{eV}$, $\phi_v = 90^\circ$)의 바닥 상태와 얼마나 겹치는지 계산해 보자. 여기서 내적은 이동하는 궤도 포락선을 떼어 낸 두 내부 밸리 상태 사이의 내적이다. A와 B에 놓인 전체 실공간 파동함수의 겹침과는 구분한다.

- 직접 내적을 구하면:
$$
\langle g(B)\mid g(A)\rangle
= \frac{1}{2}\bigl(\langle +z| - i\langle -z|\bigr)\bigl(|+z\rangle - |-z\rangle\bigr)
= \frac{1 + i}{2}.
$$
- 따라서 A의 바닥 상태가 B의 바닥 상태와 겹칠 확률은 $|\langle g(B)|g(A)\rangle|^2 = \left|\frac{1+i}{2}\right|^2 = \frac{1}{2}$이고, B의 들뜬 상태 $|e(B)\rangle$와 겹칠 확률도 $\frac{1}{2}$이다.
- 이제 전역 기저 위상을 $\theta = 30^\circ$만큼 돌려 $\phi_v'(A) = -30^\circ$, $\phi_v'(B) = +60^\circ$로 바꾸어도 위상차 $\delta\phi' = 60^\circ - (-30^\circ) = 90^\circ$는 그대로이며, 내적의 크기 제곱 $|\langle g'(B)|g'(A)\rangle|^2 = \cos^2(90^\circ/2) = \frac{1}{2}$ 역시 완전히 불변이다.

## 7.7 실제 소자에서 무엇을 확인했는가 {#sec-valley-experiments}

지금까지 세운 2준위 이론이 실제 실리콘 양자점 실험과 어떻게 맞물리는지 대표적인 세 가지 사례를 살펴보자.

**사례 1 — 원자 계단과 횡방향 구속 (Goswami et al., *Nature Physics* 2007).**
Si/SiGe 양자 점접촉(quantum point contact, QPC) 소자에서 횡방향 구속 폭과 자기장을 조절하며 밸리 준위 간격의 변화를 측정했다. 전자 파동함수가 여러 원자 계단에 넓게 걸쳐 있을 때는 서로 다른 높이의 계면에서 온 복소 결합이 상쇄되어 $E_{\mathrm{VS}}$가 작아진다. 반대로 파동함수를 더 좁은 영역에 가두어 덮는 계단의 구성을 바꾸면 상쇄가 줄어들어 $E_{\mathrm{VS}}$가 크게 늘어날 수 있으며, 이 연구에서는 최대 $1.5\,\mathrm{meV}$의 큰 밸리 준위 간격을 보고했다. 그림 7.3이 양자점의 *중심 $X$*를 옮긴 예라면, 이 실험은 포락선의 *폭 $s$*를 바꾼 실제 사례다. [2]

**사례 2 — 얽힌 스핀 쌍을 이용한 컨베이어 분광 (Volmer et al., *npj Quantum Information* 2024).**
실제 컨베이어 셔틀링 소자에서 얽힌 전자 스핀 쌍을 준비한 뒤, 한 전자를 목표 위치까지 옮겨 잠시 머물게 했다가 되돌려 스핀 판독을 수행했다. 외부 자기장을 쓸어 제만(Zeeman) 에너지 $E_Z$를 바꿀 때 스핀–밸리 회피 교차(avoided crossing, 10장·12장에서 다룬다)가 일어나는 자기장 값에서 그 위치의 $E_{\mathrm{VS}}$를 읽어 냈다. 이 방법으로 $210\,\mathrm{nm}\times 18\,\mathrm{nm}$ 영역에 걸친 실제 밸리 간격 지도를 얻고 기존 자기분광 통계와 비교했다. [4]

**사례 3 — $40\,\mathrm{nm}\times 400\,\mathrm{nm}$ 영역의 대규모 $E_{\mathrm{VS}}$ 변동 (Volmer et al., *Nature Communications* 2026).**
Si/SiGe 컨베이어 소자에서 $40\,\mathrm{nm}\times 400\,\mathrm{nm}$ 영역에 걸쳐 밸리 준위 간격 지도를 측정한 결과, $E_{\mathrm{VS}}$가 **약 $1.5\text{--}200\,\mu\mathrm{eV}$ 범위**로 최댓값이 최솟값의 약 130배였다. 논문의 그림 2는 경로별로 추출한 준위 간격과 2차원 지도를 함께 제시한다. 7.6절에서 확인했듯, 이 $E_{\mathrm{VS}}$ 지도 자체는 복소 결합의 **크기**($|\Delta_{\mathrm{int}}|=E_{\mathrm{VS}}/2$) 정보만 제공하며 각 위치의 위상 $\phi_v(X)$까지 직접 주지는 않는다. [3]

> **밸리는 운동량 공간의 두 상태($\pm z$)이며, 양자점이 실공간을 이동할 때 포락선 $|F_X|^2$가 덮는 계면·합금 무질서가 달라져 고정 bare-valley 기저의 복소 비대각 결합 $\Delta_{\mathrm{int}}(X)$가 변하기 때문에 $E_{\mathrm{VS}}(X) = 2|\Delta_{\mathrm{int}}(X)|$가 위치마다 달라진다.**

8장에서는 단일 계단을 넘어, 계면의 평균 높이가 일정하더라도 SiGe 합금 속 Ge 원자들의 무작위 배열(합금 무질서) 때문에 결합의 크기와 위상이 공간에서 어떤 상관관계를 가지며 변하는지 살펴본다.

## 이해 확인 (개념 점검)

1. 벌크 실리콘의 6개 밸리 중 $\pm z$ 두 밸리를 먼저 골라내는 물리적 원인과, 그 두 밸리를 갈라 밸리 준위 간격 $E_{\mathrm{VS}}$를 만드는 행렬원소는 각각 무엇인가?
2. 왜 밸리 준위 간격 $E_{\mathrm{VS}}$는 "$|+z\rangle$과 $|-z\rangle$ 두 bare-valley 상태의 에너지 차이"가 아니라 $2|\Delta_{\mathrm{int}}|$인가?
3. 양자점의 포락선이 원자층 계단 위를 수평으로 지나갈 때 밸리 결합이 왜 변하는지, **실공간**과 **파동벡터 공간**을 구분해 설명하라.
4. 실험으로 매우 정밀한 $E_{\mathrm{VS}}(X)$ 지도를 측정했는데도 왜 결합 위상 $\phi_v(X)$를 유일하게 복원할 수 없는가?

**1번 해설.** `(001)` Si/SiGe 양자우물의 수직 구속(종방향 유효질량 $m_l^* > m_t^*$)과 평면 인장 변형이 $\pm z$ 쌍의 에너지를 $\pm x, \pm y$ 네 밸리보다 낮추어 먼저 분리한다. 그다음 남은 $\pm z$ 쌍에 대해 계면의 급격한 퍼텐셜과 합금 조성이 만드는 복소 비대각 행렬원소 $\Delta_{\mathrm{int}}$가 두 상태를 섞어 바닥 상태 $|g\rangle$와 들뜬 상태 $|e\rangle$로 가른다.

**2번 해설.** 시간 반전 대칭(time-reversal symmetry)에 의해 결합 전 두 bare-valley 기저 상태 $|+z\rangle, |-z\rangle$의 대각 에너지는 공통값 $E_0$로 서로 같다(차이는 0). 비대각 결합 $\Delta_{\mathrm{int}}$로 행렬을 대각화하면 두 **고유상태**의 에너지가 $E_0 + |\Delta_{\mathrm{int}}|$와 $E_0 - |\Delta_{\mathrm{int}}|$로 대칭적으로 갈라지므로, 두 고유에너지의 차이인 $E_{\mathrm{VS}}$가 $2|\Delta_{\mathrm{int}}|$가 된다.

**3번 해설.** 실공간에서는 양자점 중심 $X$가 옆으로 이동하면서 포락선 $|F_X|^2$가 계단 왼쪽과 오른쪽 계면을 덮는 비중이 달라진다. 한편 두 밸리는 파동벡터 공간에서 $\pm k_0 \hat z$에 놓여 있으므로 결합 적분에 높이별 위상 인자 $e^{-2ik_0 z}$가 들어간다. 높이 $h_{\mathrm{step}}$가 다른 두 계면은 서로 $-2k_0 h_{\mathrm{step}}$만큼 다른 위상의 복소 기여를 내므로, 수평 이동으로 가중치가 바뀌면 복소 합 $\Delta_{\mathrm{int}}(X)$의 크기와 위상이 함께 변한다.

**4번 해설.** $E_{\mathrm{VS}}(X) = 2|\Delta_{\mathrm{int}}(X)|$는 복소 결합의 절댓값(복소평면 원점까지의 거리)만 반영한다. 절댓값을 취하는 과정에서 위상 인자 $e^{i\phi_v(X)}$가 사라지므로, 같은 $E_{\mathrm{VS}}$에 대응하는 복소 결합은 반지름 $E_{\mathrm{VS}}/2$인 원 위에 무한히 많이 존재한다.

## 계산 연습 문제

**문제 1 (양자우물 두께에 따른 구속 분리 비교).** 예제 7.1의 무한 우물 근사($m_l^* = 0.92\,m_0$, $m_t^* = 0.19\,m_0$)를 사용해 양자우물 두께가 $L_z = 6\,\mathrm{nm}$일 때와 $10\,\mathrm{nm}$일 때의 구속 에너지 분리 $E_{\mathrm{conf}}(\pm x, \pm y) - E_{\mathrm{conf}}(\pm z)$를 각각 계산하라. 우물이 얇을수록 $\pm z$ 분리가 어떻게 변하는가?

**문제 2 (복소 결합의 대각화와 켤레 변환).** 어떤 위치에서 밸리 간 결합이 $\Delta_{\mathrm{int}} = (6 - 8i)\,\mu\mathrm{eV}$이다.

(a) $H_v^{\mathrm{bare}}$를 행렬과 파울리 행렬 형태로 각각 적고, $E_{\mathrm{VS}}$와 위상 $\phi_v$를 구하라.

(b) 바닥 상태 $|g\rangle$를 고정 bare-valley 기저로 쓰고 $H_v^{\mathrm{bare}}|g\rangle = -|\Delta_{\mathrm{int}}||g\rangle$임을 직접 확인하라.

(c) 결합의 허수부 부호만 $+8i\,\mu\mathrm{eV}$로 바꾼 위치에서는 고유에너지와 고유벡터가 각각 어떻게 달라지는가?

**문제 3 (Si 단일 원자층 계단 모형 통과 계산).** 예제 7.3(B)의 Si 단일 원자층 계단 모형($\Delta_L = 5\,\mu\mathrm{eV}$, $\Delta_R = 5\,e^{-i\cdot 153^\circ}\,\mu\mathrm{eV}$)에서 오른쪽 확률 비율이 $w = 0.25$일 때와 $w = 0.75$일 때의 복소 결합 $\Delta_{\mathrm{int}}$, 준위 간격 $E_{\mathrm{VS}}$, 그리고 위상 $\phi_v$를 각각 구하라.

~~~{=latex}
\begin{samepage}
~~~

**문제 4 (수직 좌표 원점 이동과 위상차 불변성).** 실리콘에서 $k_0 = 0.85 \times (2\pi/a_0)$ ($a_0 = 0.5431\,\mathrm{nm}$)이다. 수직 좌표의 원점을 $z_0=0.05\,\mathrm{nm}$만큼 옮겨 $z'=z-z_0$로 쓰고, 평면파 위상 기준도 $e^{\pm ik_0 z'}$로 함께 바꾸자. 한 지점의 결합 위상 $\phi_v$는 몇 도 변하는가? 두 위치 A($\phi_v = 15^\circ$)와 B($\phi_v = 110^\circ$) 사이의 위상차 $\phi_v(B) - \phi_v(A)$는 어떻게 되는가?

~~~{=latex}
\end{samepage}
~~~

**문제 5 (급격한 변화의 극한에서 들뜸 확률).** 위치 A(위상 $\phi_v(A)$)에서 바닥 상태 $|g(A)\rangle$를 준비한 뒤, 내부 밸리 상태가 진화할 틈 없이 결합이 위치 B의 값(위상 $\phi_v(B)$)으로 바뀌었다고 하자. 이 문제는 궤도 여기나 수송 손실 없이 내부 밸리 상태만 비교하는 급격한 변화의 극한이다.

(a) B의 들뜬 상태 $|e(B)\rangle$에서 검출될 확률이 $P_e = \sin^2(\delta\phi/2)$ ($\delta\phi = \phi_v(B) - \phi_v(A)$)임을 유도하라.

(b) $\delta\phi = 60^\circ, 90^\circ, 180^\circ$일 때의 확률 $P_e$를 각각 구하고, $\delta\phi = 180^\circ$의 물리적 의미를 해석하라.

**문제 6 (대각 비대칭이 있는 2준위 모형).** 어떤 외부 효과로 두 bare-valley 상태의 대각 에너지가 달라져, 공통 에너지를 뺀 해밀토니안이 $H_v = d\,\tau_z + \operatorname{Re}\Delta\,\tau_x - \operatorname{Im}\Delta\,\tau_y$가 되었다고 하자.

(a) $d = 3\,\mu\mathrm{eV}$, $\Delta = (2 + 2\sqrt{3}i)\,\mu\mathrm{eV}$일 때 두 고유에너지와 준위 간격을 구하라.

(b) 7.5절의 단순한 관계 $E_{\mathrm{VS}} = 2|\Delta|$가 성립하려면 어떤 조건이 필요한지 설명하라.

### 계산 연습 문제 풀이

**문제 1 풀이.** $E_{\mathrm{conf}} \propto 1/L_z^2$이므로 예제 7.1의 $L_z = 8\,\mathrm{nm}$ 결과($\Delta E_{\mathrm{conf}} = 24.54\,\mathrm{meV}$)에 $(8/L_z)^2$를 곱해도 되고 직접 대입해도 된다.

- $L_z = 6\,\mathrm{nm}$: $E_z = 11.35\,\mathrm{meV}$, $E_{xy} = 54.98\,\mathrm{meV}$ $\implies$ 분리 폭 $\approx 43.6\,\mathrm{meV}$.
- $L_z = 10\,\mathrm{nm}$: $E_z = 4.09\,\mathrm{meV}$, $E_{xy} = 19.79\,\mathrm{meV}$ $\implies$ 분리 폭 $\approx 15.7\,\mathrm{meV}$.

양자우물이 얇아질수록($L_z$ 감소) 수직 구속이 강해져 $\pm z$ 쌍과 $\pm x, \pm y$ 네 밸리 사이의 분리 폭이 $1/L_z^2$에 비례해 커진다.

**문제 2 풀이.**
(a) $H_v^{\mathrm{bare}} = \begin{pmatrix} 0 & 6-8i \\ 6+8i & 0 \end{pmatrix}\,\mu\mathrm{eV} = (6\,\tau_x + 8\,\tau_y)\,\mu\mathrm{eV}$ (왜냐하면 $-\operatorname{Im}\Delta = -(-8) = +8$). 크기는 $|\Delta_{\mathrm{int}}| = \sqrt{6^2 + (-8)^2} = 10\,\mu\mathrm{eV}$이므로 $E_{\mathrm{VS}} = 20\,\mu\mathrm{eV}$다. 위상은 $\phi_v = \arctan(-8/6) \simeq -53.1^\circ$다.

(b) $e^{-i\phi_v} = \frac{6+8i}{10} = \frac{3+4i}{5}$이므로 $|g\rangle = \frac{1}{\sqrt{2}}\begin{pmatrix} 1 \\ -\frac{3+4i}{5}\end{pmatrix}$. 행렬을 곱하면:
$$
\frac{H_v^{\mathrm{bare}}|g\rangle}{\mu\mathrm{eV}}
= \frac{1}{\sqrt{2}}\begin{pmatrix} -(6-8i)\frac{3+4i}{5} \\ 6+8i \end{pmatrix}
= \frac{1}{\sqrt{2}}\begin{pmatrix} -10 \\ 6+8i \end{pmatrix}
= -10\,|g\rangle .
$$
(c) $\Delta_{\mathrm{int}} = (6 + 8i)\,\mu\mathrm{eV}$로 바뀌어도 크기는 $10\,\mu\mathrm{eV}$로 같으므로 고유에너지($\pm 10\,\mu\mathrm{eV}$)와 $E_{\mathrm{VS}} = 20\,\mu\mathrm{eV}$는 변하지 않는다. 반면 위상이 $-53.1^\circ$에서 $+53.1^\circ$로 바뀌므로 $|-z\rangle$ 앞의 계수가 $-\frac{3+4i}{5\sqrt{2}}$에서 $-\frac{3-4i}{5\sqrt{2}}$로 달라진다.

~~~{=latex}
\begin{samepage}
~~~

**문제 3 풀이.** $\Delta_L = 5.000\,\mu\mathrm{eV}$, $\Delta_R \simeq (-4.455 - 2.270i)\,\mu\mathrm{eV}$를 $\Delta_{\mathrm{int}} = (1-w)\Delta_L + w\Delta_R$에 대입한다.

- $w = 0.25$: $\Delta_{\mathrm{int}} = 0.75(5) + 0.25(-4.455 - 2.270i) \simeq 2.636 - 0.567i\,\mu\mathrm{eV}$. 크기 $|\Delta_{\mathrm{int}}| \simeq 2.697\,\mu\mathrm{eV}$, 준위 간격 $E_{\mathrm{VS}} \simeq 5.39\,\mu\mathrm{eV}$, 위상 $\phi_v \simeq -12.1^\circ$.
- $w = 0.75$: $\Delta_{\mathrm{int}} = 0.25(5) + 0.75(-4.455 - 2.270i) \simeq -2.091 - 1.702i\,\mu\mathrm{eV}$. 크기 $|\Delta_{\mathrm{int}}| \simeq 2.697\,\mu\mathrm{eV}$, 준위 간격 $E_{\mathrm{VS}} \simeq 5.39\,\mu\mathrm{eV}$, 위상 $\phi_v \simeq -140.9^\circ$.

두 위치의 준위 간격은 $5.39\,\mu\mathrm{eV}$로 똑같지만 결합 위상은 약 $129^\circ$나 다르다.

~~~{=latex}
\end{samepage}
~~~

**문제 4 풀이.** $2k_0 z_0 = 2 \times 0.85 \times \frac{2\pi}{0.5431} \times 0.05 \simeq 0.983\,\mathrm{rad} \simeq 56.3^\circ$. 따라서 모든 위치의 위상이 $+56.3^\circ$씩 더해져 $\phi_v'(A) = 71.3^\circ$, $\phi_v'(B) = 166.3^\circ$가 된다. 그러나 두 위치의 위상차는 $\phi_v'(B) - \phi_v'(A) = 166.3^\circ - 71.3^\circ = 95^\circ$로 원래의 $110^\circ - 15^\circ = 95^\circ$와 완전히 같다.

**문제 5 풀이.**
(a) B의 들뜬 상태 브라 $\langle e(B)| = \frac{1}{\sqrt{2}}\bigl(\langle +z| + e^{+i\phi_v(B)}\langle -z|\bigr)$와 A의 바닥 상태 켓 $|g(A)\rangle = \frac{1}{\sqrt{2}}\bigl(|+z\rangle - e^{-i\phi_v(A)}|-z\rangle\bigr)$를 내적하면:
$$
\langle e(B)\mid g(A)\rangle = \frac{1 - e^{i(\phi_v(B)-\phi_v(A))}}{2} = \frac{1 - e^{i\delta\phi}}{2}.
$$
절댓값 제곱을 계산하면:
$$
P_e = \frac{(1 - \cos\delta\phi)^2 + \sin^2\delta\phi}{4} = \frac{2 - 2\cos\delta\phi}{4} = \sin^2\!\left(\frac{\delta\phi}{2}\right).
$$
(b) $\delta\phi = 60^\circ \implies P_e = \sin^2(30^\circ) = 0.25$ ($25\%$); $\delta\phi = 90^\circ \implies P_e = \sin^2(45^\circ) = 0.50$ ($50\%$); $\delta\phi = 180^\circ \implies P_e = \sin^2(90^\circ) = 1.00$ ($100\%$). 위상이 $180^\circ$ 뒤집히면 A의 바닥 상태 $\frac{1}{\sqrt{2}}(|+z\rangle - e^{-i\phi_A}|-z\rangle)$가 정확히 B의 들뜬 상태 $\frac{1}{\sqrt{2}}(|+z\rangle + e^{-i(\phi_A+\pi)}|-z\rangle)$와 일치한다. $e^{-i(\phi_A+\pi)}=-e^{-i\phi_A}$이다. 이 급격한 변화의 극한에서는 들뜬 상태가 나올 확률이 100%다.

**문제 6 풀이.**
(a) $|\Delta| = \sqrt{2^2 + (2\sqrt{3})^2} = \sqrt{4 + 12} = 4\,\mu\mathrm{eV}$. 특성방정식 $(d-E)(-d-E) - |\Delta|^2 = 0$에서 $E^2 = d^2 + |\Delta|^2 = 3^2 + 4^2 = 25$이므로 두 고유에너지는 $\pm 5\,\mu\mathrm{eV}$, 준위 간격은 $E_{\mathrm{VS}} = 10\,\mu\mathrm{eV}$다.

(b) 단순 관계 $E_{\mathrm{VS}} = 2|\Delta|$는 두 bare-valley의 대각 에너지 차이가 0($d = 0$)일 때만 정확히 성립한다.

### 참고문헌

1. M. P. Losert et al., *PRX Quantum* **5**, 040322 (2024). §III.A, 식 (1)–(3), Appendix E. [DOI](https://doi.org/10.1103/PRXQuantum.5.040322)
2. S. Goswami et al., *Nature Physics* **3**, 41–45 (2007). 계면 계단과 횡방향 구속. [DOI](https://doi.org/10.1038/nphys475)
3. M. Volmer et al., *Nature Communications* **17**, 5448 (2026). 그림 2와 밸리 준위 간격 지도. [DOI](https://doi.org/10.1038/s41467-026-74382-5)
4. M. Volmer et al., *npj Quantum Information* **10**, 61 (2024). 스핀 신호로 측정한 밸리 준위 간격 지도. [DOI](https://doi.org/10.1038/s41534-024-00852-7)
5. M. Friesen et al., *Physical Review B* **75**, 115318 (2007). 계면 높이와 결합 위상. [DOI](https://doi.org/10.1103/PhysRevB.75.115318)
6. M. Künne et al., *Nature Communications* **15**, 4977 (2024). SpinBus 밸리 해밀토니안, 식 (5). [DOI](https://doi.org/10.1038/s41467-024-49182-4)
