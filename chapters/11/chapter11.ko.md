---
title: "스핀–밸리 결합의 기원"
lang: ko-KR
footer: "실리콘 양자점과 스핀 큐비트  /  11장"
---

# 11장. 스핀–밸리 결합의 기원

10장에서 제만 간격 $E_Z$와 밸리 준위 간격 $E_{\mathrm{VS}}$가 같아질 때 두 곱상태 $|\uparrow, g\rangle$와 $|\downarrow, e\rangle$의 에너지가 교차한다는 사실을 확인했다. 그러나 **에너지가 같아진다고 해서 두 상태가 저절로 뒤섞이거나 스핀이 뒤집히는 것은 아니다.** 7–9장에서 다룬 순수 2준위 밸리 블록 $H_v$를 아무리 정확히 알아도, 그것만으로는 스핀과 밸리가 서로 어떻게 연결되는지 결정되지 않는다.

교차점에 실제로 회피 교차(avoided crossing)가 열릴지, 정지한 양자점에서 스핀 수명 $T_1$이 왜 공명 부근에서 급격히 무너지는지는 두 상태를 잇는 **유효 결합 행렬 원소 $M$**과 환경에 대한 결합을 함께 보면 이해할 수 있다. 이 장에서는 궤도까지 포함한 미시적 해밀토니안에서 저에너지 4준위 공간으로 투영(projection)해 $M$을 얻는 원리부터, 종방향 에너지 이동과 횡방향 스핀 반전의 구분, 그리고 정지 양자점의 스핀 이완 핫스폿(hot spot)까지 차례로 파헤친다.

## 11.1 어느 항이 어느 상태를 바꾸는가 {#sec-microscopic-hamiltonian}

스핀과 밸리의 결합을 임의로 가정하지 않으려면 양자점 속 전자가 겪는 전체 미시적(microscopic) 해밀토니안에서 출발해야 한다. 스핀의 양자화 축은 양자점 중심의 정자기장 방향으로 잡고, $|\uparrow\rangle$의 에너지를 $+E_Z/2$, $|\downarrow\rangle$의 에너지를 $-E_Z/2$로 정한다. 이 스핀 축은 결정의 성장 방향 `[001]`을 뜻하는 밸리 표지 $\pm z$와 별개다. 밸리는 7장의 고정 bare-valley 기저 $\{|+z\rangle, |-z\rangle\}$에서 시작한다.

$$
H_{\mathrm{micro}}
= H_{\mathrm{orb}} + U_{\mathrm{int}}
+ \frac{g\mu_B}{2}\,\mathbf B(\mathbf r)\cdot\boldsymbol\sigma
+ H_{\mathrm{SO}}.
$$

각 항이 담당하는 물리적 출처는 다음과 같다.

- **$H_{\mathrm{orb}}$ (궤도 항):** 양자점의 운동에너지와 게이트·양자우물이 만드는 매끄러운 구속 퍼텐셜을 담는다. 바닥 $s$-궤도와 높은 $p, d$-궤도 사이의 에너지 간격($\Delta E_{\mathrm{orb}} \sim 1\text{--}3\,\mathrm{meV}$)을 정한다.
- **$U_{\mathrm{int}}$ (계면·합금 퍼텐셜):** 원자층 단차, 거칠기, 합금 무질서를 포함하며 밸리 파동함수와 밸리 간 결합 $\Delta_{\mathrm{int}}$를 결정한다.
- **$\frac{g\mu_B}{2}\mathbf B(\mathbf r)\cdot\boldsymbol\sigma$ (위치 의존 제만 항):** 외부 균일 자기장과 마이크로자석 등이 만드는 공간 변화 자기장 $\mathbf B(\mathbf r)$을 모두 포함한다.
- **$H_{\mathrm{SO}}$ (고유·계면 스핀–궤도 결합):** Si/SiGe 양자우물에서는 계면의 반전 대칭 깨짐이 고유 SOC의 주요 원인이다. 대표적인 계면 모형에서 Rashba형은 $p_y\sigma_x-p_x\sigma_y$, Dresselhaus형은 $p_x\sigma_x-p_y\sigma_y$의 운동량–스핀 조합을 포함한다. 계면 프로파일을 포함한 연산자를 밸리–궤도 상태에 투영하면 스핀과 밸리가 함께 바뀌는 비대각 행렬원소에 기여할 수 있다. [3]

균일 자기장의 제만 항은 스핀에만 작용한다. 고유 SOC에서는 운동량이 스핀과 결합하고, 합성 SOC에서는 위치에 따라 달라지는 제만 항이 전자의 위치와 스핀을 연결한다. 양자점 중심을 조금 흔들면 전자 파동함수의 공간 분포가 바뀐다. 이를 원래 점의 궤도 기저로 전개하면 들뜬 궤도의 작은 성분으로 나타나며, 실제 궤도 여기 없이도 이 변위로 스핀을 구동할 수 있다.

> **중복 계산 주의:** 개념 도식에서 자기장 기울기 효과를 따로 강조하려고 $H_{\mathrm{micro}} = H_{\mathrm{orb}} + U_{\mathrm{int}} + H_Z + H_{\mathrm{SO}} + H_{\mathrm{grad}}$처럼 분리해 적기도 한다. 만약 $H_Z$ 안에 이미 위치 의존 전체 자기장 $\mathbf B(\mathbf r)$이 다 들어 있다면, $H_{\mathrm{grad}}$를 똑같은 제만 상호작용으로 한 번 더 더해선 안 된다. 위치 기울기 항은 $\mathbf B(\mathbf r)$을 양자점 중심 주변에서 전개해 꺼내는 부분항이다.

스핀에만 작용하는 항($H_s \otimes I_v$)이나 밸리에만 작용하는 항($I_s \otimes H_v$)은 두 자유도를 섞지 못한다. 예를 들어 $I_s \otimes H_v$의 양쪽에 스핀이 서로 다른 두 상태를 놓으면 $\langle\uparrow|I_s|\downarrow\rangle = 0$이다. 공명하는 두 상태를 직접 연결하려면 스핀과 밸리 양쪽의 비대각 원소가 필요하다. 저에너지 모형에서는 이 결합이 직접 항으로 나타날 수도 있고, 높은 궤도를 거치는 과정에서 생길 수도 있다.


## 11.2 네 상태만 남기면 높은 궤도의 효과는 어디로 가나 — $\mathcal P/\mathcal Q$ 투영 {#sec-orbital-projection}

양자점 속 전자에는 무한히 많은 높은 궤도 들뜬 상태($p, d, \dots$)가 존재하지만, 우리가 큐비트로 다루는 저에너지 공간은 가장 낮은 궤도($s$-궤도)에 스핀 2개와 밸리 2개를 곱한 **4개 상태**다. 전체 힐베르트 공간을 둘로 나누자.

- **$\mathcal P$ 공간 ($\dim\mathcal P = 4$):** 관심 있는 저에너지 4준위 공간(바닥 $s$-궤도의 스핀 $2 \times$ 밸리 $2$).
- **$\mathcal Q$ 공간 ($\dim\mathcal Q = N - 4$, 연속 공간에서는 무한 차원):** $\mathcal P$를 제외한 나머지 모든 높은 궤도 들뜬 공간.

기호 $P$와 $Q$는 각각 $\mathcal P$와 $\mathcal Q$로 상태를 보내는 **투영 연산자(projection operator)**를 뜻한다($P + Q = I$, $P^2 = P$, $Q^2 = Q$, $PQ = 0$).

### 블록 행렬 소거법으로 $H_{\mathrm{eff}}(E)$ 유도하기

임의의 전체 상태 $|\psi\rangle$를 저에너지 성분 $|\psi_P\rangle = P|\psi\rangle$와 고에너지 성분 $|\psi_Q\rangle = Q|\psi\rangle$의 합($|\psi\rangle = |\psi_P\rangle + |\psi_Q\rangle$)으로 나눈다. 원래 정상상태 슈뢰딩거 방정식 $H(|\psi_P\rangle + |\psi_Q\rangle) = E(|\psi_P\rangle + |\psi_Q\rangle)$의 양변 왼쪽에 $P$와 $Q$를 각각 곱하면 두 줄의 연립식이 된다.

$$
\begin{aligned}
(PHP)|\psi_P\rangle + (PHQ)|\psi_Q\rangle &= E|\psi_P\rangle,\\
(QHP)|\psi_P\rangle + (QHQ)|\psi_Q\rangle &= E|\psi_Q\rangle .
\end{aligned}
$$

연산자 곱 $PHQ$는 오른쪽에서 왼쪽으로 읽는다: **입력이 $\mathcal Q$ 공간에 있고, $H$가 작용한 결과 중 $\mathcal P$ 공간 성분만 취한다.** 둘째 식을 $|\psi_Q\rangle$에 대해 풀면 $|\psi_Q\rangle = (EI_Q - QHQ)^{-1} QHP|\psi_P\rangle$가 되고, 이를 첫째 식에 대입해 $|\psi_Q\rangle$를 소거하면 Löwdin 투영 유효 해밀토니안이 나온다. 이 소거는 $E$가 $QHQ$의 스펙트럼 밖에 있을 때 정확하다. [1]

$$
\boxed{H_{\mathrm{eff}}(E) = PHP + PHQ(EI_Q - QHQ)^{-1}QHP.}
$$

### 직접 작용($PHP$) vs 간접 작용($Q$ 경유)의 물리적 의미와 실례

이 수식은 추상적인 행렬 조작이 아니라 아주 생생한 물리적 그림을 담고 있다.

- **첫째 항 $PHP$ (직접 작용 — $\mathcal P$ 내부에 머무는 상호작용):** 초기 상태가 $s$-궤도 4준위 공간($\mathcal P$)의 임의 중첩일 때, 상호작용을 겪고 나서도 높은 궤도로 들뜨지 않고 그대로 $s$-궤도 4준위 안에서만 상태가 변하는 작용이다.
  - *실례 1:* 균일한 $\mathbf B_0$의 제만 항은 $s$-궤도 안에서 스핀에만 작용한다.
  - *실례 2:* 완벽히 평평한 계면 퍼텐셜 $U_{\mathrm{qw}}(z)$는 수평 $s$-궤도 모양을 유지한 채 $+z$와 $-z$ 밸리만 섞는다.
- **둘째 항 $PHQ(EI_Q - QHQ)^{-1}QHP$ (간접 작용 — $\mathcal Q$를 살짝 빌려 찌그러졌다 돌아오는 과정):** 높은 $p$-궤도($\mathcal Q$)는 바닥 $s$-궤도보다 에너지가 $1\text{--}3\,\mathrm{meV}$ 높아서 저에너지 전자가 실제로 $p$-궤도에 올라가 눌러앉을 수는 없다. 그러나 자기장 기울기나 비대칭 전기장이 걸리면 $s$-궤도 전자 구름이 한쪽으로 살짝 찌그러진다. 양자역학에서 찌그러진 $s$-궤도는 바닥 궤도와 작은 들뜬 궤도 성분의 중첩으로 표현된다.
  - $QHP$가 준 진폭에 에너지 분모를 적용한 뒤, $PHQ$가 이를 다른 밸리의 $s$-궤도와 연결하면, **1차 직접 항($PHP$)에는 없던 새로운 유효 스핀–밸리 결합이 $\mathcal P$ 공간 안에 생성된다.**
- **왜 높은 궤도 에너지의 '역수' $(E - E_q)^{-1}$가 곱해지는가?** 들뜬 $p$-궤도의 에너지 장벽 $\Delta E_{\mathrm{orb}} = E_q - E$가 높을수록 전자가 그곳을 가상으로 빌려 올 수 있는 비중은 작아져야 한다. 분모 $(E - E_q) \approx -\Delta E_{\mathrm{orb}}$의 역수가 곱해지므로, 장벽이 무한히 높으면($\Delta E_{\mathrm{orb}} \to \infty$) 높은 궤도의 영향이 0으로 사라지는 것이 물리적으로 자연스럽다. (단, 높은 궤도가 실제로 점유될 만큼 가까우면 투영 근사 대신 그 궤도까지 명시적 기저에 포함해야 한다.)


## 11.3 자기장 기울기와 계면이 함께 만드는 행렬 원소 {#sec-synthetic-spin-orbit}

이제 11.2절의 추상적 투영 식을 실제 실리콘 양자점의 **자기장 기울기(합성 SOC) + 계면 거칠기**에 대입해 보자. 양자점 중심 $X$ 부근에서 국소 스핀 축에 수직인 횡방향 자기장 $B_\perp(x)$를 수평 변위 $\xi = x - X$에 대해 1차 테일러 전개한다($b_\perp = \partial_x B_\perp|_X$).

$$
B_\perp(X + \xi) \simeq B_\perp(X) + b_\perp\,\xi
\quad\Longrightarrow\quad
H_{\mathrm{grad}} = \frac{g\mu_B}{2}\,b_\perp\,\sigma_x\otimes \xi .
$$

이 식 하나에 두 가지 중요한 대칭성과 결합 구조가 들어 있다.

1. **왜 위치 연산자 $\xi$가 $s$-궤도를 $p$-궤도로 올리는가?** 대칭적인 가로 구속 우물에서 바닥 $s$-궤도는 좌우 대칭인 **우함수(even)**이고, 위치 연산자 $\xi$는 좌우 반대칭인 **기함수(odd)**다. 따라서 $\langle s|\xi|s\rangle = 0$이다(우함수 $\times$ 기함수 $\times$ 우함수 적분 $= 0$). 반면 첫 들뜬 $p$-궤도는 기함수이므로 $\langle p|\xi|s\rangle$가 대칭상 허용된다. 일반적인 구속에서는 다른 홀수 패리티 궤도에도 연결될 수 있다.
2. **궤도 올림과 스핀 뒤집힘이 왜 동시에 일어나는가?** $H_{\mathrm{grad}}$에서 $\xi$와 $\sigma_x$가 덧셈이 아니라 **곱셈($\sigma_x\otimes \xi$)**으로 한 몸처럼 묶여 있기 때문이다. 따라서 $H_{\mathrm{grad}}$가 $|\uparrow, +z, s\rangle$에 한 번 작용하면 $\xi$의 $s\to p$ 원소와 $\sigma_x$의 $\uparrow\to\downarrow$ 원소가 곱해져 $|\downarrow,+z,p\rangle$ 성분을 만든다.
3. **2단계에서 궤도 내림($p \to s$)과 밸리 바꿈($+z \to -z$)이 왜 함께 일어나는가?** 완벽히 평평한 계면 퍼텐셜 $U(z)$는 $\xi$에 무관하므로 $\langle s|U(z)|p\rangle = 0$이다. 반면 원자층 단차나 거칠기가 있는 실제 계면 퍼텐셜 $U_{\mathrm{int}}(\xi, z)$는 수평 비대칭($\xi$ 의존성)과 수직 급격 변화($z$ 의존성)를 동시에 가진다. $\xi$ 비대칭이 기함수 $p$-궤도를 우함수 $s$-궤도로 내리면서, 같은 퍼텐셜의 $z$ 변화가 $+z$를 $-z$로 섞어 $|\downarrow, -z, s\rangle$로 돌려보낸다.

### 이차 유효 결합에 나타나는 네 가지 경로

기준 해밀토니안 $H_0$이 $\mathcal P$와 $\mathcal Q$를 연결하지 않는 모형에서 섭동을 $V=H_{\mathrm{grad}}+U_{\mathrm{int}}$로 잡자. 이차 근사에서 가운데 분모 $R_Q=(EI_Q-QH_0Q)^{-1}$를 두고 $PVQR_QQVP$의 양쪽 $V$를 전개하면 네 경로가 생긴다. 그림 11.1(b)는 분모를 생략해 경로 순서만 보여 준다.

- **교차항 2개 ($U_{\mathrm{int}}\!\leftarrow\! H_{\mathrm{grad}}$ 및 $H_{\mathrm{grad}}\!\leftarrow\! U_{\mathrm{int}}$):** 한 단계에서 스핀을 뒤집고 다른 단계에서 밸리를 바꾸므로, 두 순서 모두 유효 스핀–밸리 결합에 기여할 수 있다. 허용된 원소를 복소 진폭으로 더한다.
- **제곱항 2개 ($H_{\mathrm{grad}}\!\leftarrow\! H_{\mathrm{grad}}$ 및 $U_{\mathrm{int}}\!\leftarrow\! U_{\mathrm{int}}$):** $H_{\mathrm{grad}}$가 두 번 작용하면 이 그림처럼 중간 분모가 스핀과 밸리에서 대각이고 기울기 항이 밸리를 보존하면, 두 번의 스핀 반전 뒤 스핀이 원래대로 돌아와 대각 에너지를 보정한다. $U_{\mathrm{int}}$가 두 번 작용하면 스핀은 건드리지 않은 채 **순수 밸리 에너지 및 $\Delta_{\mathrm{int}}$ 보정**에만 기여한다.

![**그림 11.1.** (a) $Q$ 공간의 높은 $p$-궤도를 징검다리로 삼는 2단계 가상 과정. 1단계에서 자기장 기울기가 궤도와 스핀을 동시에 바꾸고($s\to p, \uparrow\to\downarrow$), 2단계에서 거친 계면 퍼텐셜이 궤도를 내리며 밸리를 바꾼다($p\to s, +z\to -z$). (b) $(H_{\mathrm{grad}} + U_{\mathrm{int}})^2$ 전개에서 나타나는 4가지 경로의 역할 분리. 두 교차항이 스핀–밸리 결합을 만들고, 두 제곱항은 대각 에너지·순수 밸리 보정으로 분리된다.](figures/virtual-orbital.png){#fig-virtual-orbital}

**예제 11.1 (가상 궤도 경로의 크기 어림).** 중간 상태 $|q\rangle = |\downarrow, +z, p\rangle$에 대해 $\langle q|H_{\mathrm{grad}}|A\rangle = 20\,\mu\mathrm{eV}$, $\langle B|U_{\mathrm{int}}|q\rangle = 20\,\mu\mathrm{eV}$이고, 궤도 에너지 간격이 $E - E_q = -1000\,\mu\mathrm{eV}$ ($-1\,\mathrm{meV}$)라면 이 단일 가상 경로가 만드는 유효 행렬 원소는 다음과 같다.

$$
\langle B|H_{\mathrm{eff}}|A\rangle_{\mathrm{via}\ q}
= \frac{\langle B|U_{\mathrm{int}}|q\rangle\langle q|H_{\mathrm{grad}}|A\rangle}{E - E_q}
= \frac{20 \times 20}{-1000} = -0.40\,\mu\mathrm{eV}.
$$

높은 궤도 장벽이 2배 커지면($-2\,\mathrm{meV}$) 이 기여는 정확히 절반($-0.20\,\mu\mathrm{eV}$)으로 줄어든다.

### 밸리 간 쌍극자 모멘트와 Hosseinkhani & Burkard (2021, 2022) 사례

앞선 가상 경로를 조금 다른 관점에서 볼 수도 있다. 먼저 계면 단차·거칠기가 포함된 궤도–밸리 고유상태 $|g\rangle, |e\rangle$를 구해 두었다면, 횡방향 자기장 기울기 항 $H_{\mathrm{grad}} = \frac{g\mu_B}{2}b_\perp\,\sigma_x\otimes\xi$가 만드는 스핀–밸리 결합 행렬 원소 $M_{\mathrm{syn}}$은 세 인자의 곱으로 정확히 쪼개진다. [2, 3]

$$
M_{\mathrm{syn}}
= \langle\uparrow, g\mid H_{\mathrm{grad}}\mid\downarrow, e\rangle
= \underbrace{\frac{g\mu_B}{2}\,b_\perp}_{\text{자기장 기울기}}
\times \underbrace{\langle\uparrow|\sigma_x|\downarrow\rangle}_{=\,1}
\times \underbrace{\langle g|\xi|e\rangle}_{\text{밸리 간 위치 행렬원소 } r_{ge}^{(x)}}.
$$

여기서 $d_{ge} = -e\langle g|\xi|e\rangle$가 바로 **밸리 간 쌍극자 모멘트(intervalley dipole moment)**다.

- **평평한 계면:** 횡방향과 밸리가 분리되는 평평한 계면 모형에서는 두 밸리가 같은 횡방향 궤도를 공유하고 밸리 성분이 직교하므로 $\langle g|\xi|e\rangle = 0 \implies M_{\mathrm{syn}} = 0$이다(그림 11.2(a) 점선).
- **원자층 단차·거칠기가 있는 계면:** 계면 퍼텐셜이 밸리와 횡방향 궤도를 함께 섞으면 $\langle g|\xi|e\rangle$가 0이 아닐 수 있다. 두 밀도 분포의 중심은 대각 원소 $\langle g|\xi|g\rangle,\langle e|\xi|e\rangle$로 정해진다. 비대각 원소는 두 상태의 파동함수와 상대위상이 들어간 겹침 적분이므로 밀도 그림만으로 그 값을 알 수 없다.
- **중요한 교훈:** *"계면 거칠기는 $\Delta_{\mathrm{int}}$만 만들고, 자기장 기울기는 그와 무관하게 독립적인 스핀–밸리 결합을 만든다"*고 떼어 놓을 수 없다. 자기장 기울기 $b_\perp$가 아무리 커도 계면 조건 때문에 $\langle g|\xi|e\rangle = 0$이 되는 위치에서는 이 경로의 스핀–밸리 결합이 통째로 사라진다. (단, 계면에 의한 궤도 혼합을 이미 $|g\rangle, |e\rangle$에 넣어 $\langle g|\xi|e\rangle$를 계산했다면, 같은 궤도 혼합을 11.2절의 가상 경로로 중복해 더하지 않도록 주의해야 한다.)

![**그림 11.2.** (a) 계면 구조가 두 밸리 상태의 횡방향 밀도를 바꿀 수 있음을 보이는 개념도. 비대각 쌍극자는 파동함수 겹침으로 구한다. (b) 합성 SOC 진폭 $M_{\mathrm{syn}}(b_\perp)$($r_{ge}^{(x)} = 1.5\,\mathrm{nm}$)과 고유 SOC 진폭 $|M_{\mathrm{SOC}}| = 40\,\mathrm{neV}$의 보강·상쇄 간섭. 반대 부호일 때 $b_\perp \approx 0.46\,\mathrm{mT/nm}$에서 총 결합이 완전히 상쇄된다.](figures/dipole-and-interference.png){#fig-dipole-and-interference}

**예제 11.2 (합성 SOC 크기 계산 및 고유 SOC와의 상쇄 간섭 — Hosseinkhani & Burkard 2022).**
$g = 2$, $\mu_B = 57.88\,\mu\mathrm{eV/T}$, 횡방향 자기장 기울기 $b_\perp = 0.50\,\mathrm{mT/nm} = 5.0\times 10^{-4}\,\mathrm{T/nm}$, 밸리 간 위치 행렬원소 $|\langle g|\xi|e\rangle| = 1.0\,\mathrm{nm}$일 때 합성 SOC 기여는 다음과 같다.

$$
|M_{\mathrm{syn}}|
= \frac{2 \times 57.88\,\mu\mathrm{eV/T}}{2} \times (5.0\times 10^{-4}\,\mathrm{T/nm}) \times 1.0\,\mathrm{nm}
\simeq 0.0289\,\mu\mathrm{eV} = 28.9\,\mathrm{neV}.
$$

두 경로가 같은 공명 상태를 연결할 때, 고유 SOC 진폭 $M_{\mathrm{SOC}}$(여기서는 $|M_{\mathrm{SOC}}|=20\,\mathrm{neV}$)를 더한 전체 결합의 크기는 $|M_{\mathrm{syn}} + M_{\mathrm{SOC}}|$다. EDSR 라비 진동수에는 구동 전기장과 해당 큐비트 두 상태 사이의 별도 전이 쌍극자가 들어간다. 같은 부호면 $48.9\,\mathrm{neV}$로 보강되지만, 반대 부호면 $8.9\,\mathrm{neV}$로 크게 상쇄된다. 실제로 Hosseinkhani & Burkard(2022)는 계면과 자기장 기울기의 두 경로가 EDSR 전이 진폭에서 상쇄되어 구동이 약해질 수 있음을 이론 계산으로 보였다. [3]

> **미시 계산 도구 노트 (1-band 유효질량 vs 2-band $\mathbf k\cdot\mathbf p$ vs Tight-Binding — Salamone et al. 2026):** 지금까지 7–10장에서 쓴 출발점은 두 밸리가 같은 포락선 $F(\mathbf r)$을 공유한다고 두는 **1-band 유효질량 근사**다. 반면 $\langle g|\xi|e\rangle$ 같은 밸리–궤도 혼합을 정밀히 계산하려면, 원자 수십만 개의 궤도를 일일이 푸는 무거운 **원자 단위 tight-binding(TB)** 외에도 실리콘 브릴루앙 영역 경계 $X$점($k_z = 2\pi/a_0$)에서 축퇴된 두 전도대($\Delta_1, \Delta_2'$)를 결합 방정식으로 푸는 저비용 **2-band $\mathbf k\cdot\mathbf p$ 모델**을 쓸 수 있다. Salamone 등(2026)은 2-band $\mathbf k\cdot\mathbf p$ 모델만으로 TB와 정량 비교 가능한 $E_{\mathrm{VS}}$, 밸리–궤도 혼합, 밸리 간 쌍극자 행렬원소를 효율적으로 얻을 수 있음을 보였다. [7]


## 11.4 $4\times 4$ 해밀토니안에서 공명 $2\times 2$ 블록 $H_{\mathrm{res}}$ 오려내기 {#sec-four-state-resonance}

이제 투영을 마친 저에너지 4준위 공간의 전체 $4\times 4$ 해밀토니안을 적어 보자. 기저 순서는 스핀 고유상태와 순간 밸리 고유상태의 곱인 **$(|\uparrow, e\rangle,\, |\uparrow, g\rangle,\, |\downarrow, e\rangle,\, |\downarrow, g\rangle)$**로 둔다. 두 에너지 간격의 합을 $\Sigma = E_Z + E_{\mathrm{VS}}$, 차를 $\delta = E_Z - E_{\mathrm{VS}}$라 쓰면, 결합이 없을 때 네 상태의 에너지는 위에서부터 $+\Sigma/2$, $+\delta/2$, $-\delta/2$, $-\Sigma/2$다.

여기에 투영된 스핀–밸리 결합 항 $H_{\mathrm{sv}}^{\mathrm{proj}}$의 원소들($w_{jk} = w_{kj}^*$ 및 공명 결합 $M = \langle\uparrow, g|H_{\mathrm{sv}}^{\mathrm{proj}}|\downarrow, e\rangle$)을 모두 채워 넣으면 전체 $4\times 4$ 행렬 $H_4$는 다음과 같다.

$$
H_4 =
\begin{pmatrix}
+\Sigma/2 + w_{11} & w_{12} & w_{13} & w_{14}\\
w_{12}^* & +\delta/2 + w_{22} & M & w_{24}\\
w_{13}^* & M^* & -\delta/2 + w_{33} & w_{34}\\
w_{14}^* & w_{24}^* & w_{34}^* & -\Sigma/2 + w_{44}
\end{pmatrix}.
$$

![**그림 11.3.** (a) $E_Z = 50\,\mu\mathrm{eV}$, $|M| = 2\,\mu\mathrm{eV}$인 4준위 에너지 스펙트럼. 맨 위 $|\uparrow,e\rangle$($+\Sigma/2$)와 맨 아래 $|\downarrow,g\rangle$($-\Sigma/2$)는 공명점에서 멀리 떨어져 있고, 오직 가운데 두 상태 $|\uparrow,g\rangle, |\downarrow,e\rangle$만 $\delta = 0$에서 교차하며 간격 $2|M| = 4\,\mu\mathrm{eV}$가 열린다. (b) 전체 $4\times 4$ 행렬 $H_4$에서 가운데 $2\times 2$ 블록 $H_{\mathrm{res}}$(청록색 강조 상자)를 오려내는 구조.](figures/four-levels.png){#fig-four-levels}

왜 하필 $\{|\uparrow, g\rangle, |\downarrow, e\rangle\}$ 두 상태만 공명하는가? $E_Z > 0, E_{\mathrm{VS}} > 0$이므로 1행($|\uparrow, e\rangle$)은 $+\Sigma/2$로 항상 가장 높고 4행($|\downarrow, g\rangle$)은 $-\Sigma/2$로 항상 가장 낮아 절대 만날 수 없다. 오직 가운데 2행($|\uparrow, g\rangle$)과 3행($|\downarrow, e\rangle$)만 $E_Z \approx E_{\mathrm{VS}}$에서 에너지가 0 부근으로 접근한다.

따라서 바깥 두 준위와의 결합이 공명쌍에서 각 바깥 준위까지의 실제 에너지 간격에 비해 충분히 약할 때, $H_4$의 가운데 $2\times 2$ 블록(2–3행, 2–3열)만 오려내어 공통 평균 에너지 $(w_{22}+w_{33})/2$를 빼면 공명 부근의 유효 $2\times 2$ 해밀토니안 $H_{\mathrm{res}}$를 얻는다. [4, 5]

$$
H_{\mathrm{res}}
= \begin{pmatrix} +\delta_{\mathrm{eff}}/2 & M \\ M^* & -\delta_{\mathrm{eff}}/2 \end{pmatrix}
= \frac{\delta_{\mathrm{eff}}}{2}\,\eta_z + \operatorname{Re}M\,\eta_x - \operatorname{Im}M\,\eta_y,
$$

$$
\delta_{\mathrm{eff}} = (E_Z - E_{\mathrm{VS}}) + (w_{22} - w_{33}),
\qquad
M = \langle\uparrow, g\mid H_{\mathrm{sv}}^{\mathrm{proj}}\mid\downarrow, e\rangle .
$$

여기서 $\eta_x, \eta_y, \eta_z$는 스핀이나 밸리 단독 행렬이 아니라 선택된 두 공명 상태 $\{|\uparrow, g\rangle, |\downarrow, e\rangle\}$ 사이에서만 작용하는 파울리 행렬이다. $H_{\mathrm{res}}$를 대각화하면 두 공명 고유상태 사이의 에너지 간격은 다음과 같다.

$$
\boxed{G = \sqrt{\delta_{\mathrm{eff}}^2 + 4|M|^2},
\qquad
\text{공명}(\delta_{\mathrm{eff}} = 0)\text{에서의 간격} = 2|M|.}
$$


## 11.5 종방향 에너지 이동 vs 횡방향 스핀 반전 — 16개 파울리 전개와 SpinBus 사례 {#sec-longitudinal-and-transverse}

4준위 공간의 임의의 에르미트 해밀토니안은 스핀 파울리 행렬 $\sigma_i$ ($i=0,x,y,z$)와 밸리 파울리 행렬 $\tau_j$ ($j=0,x,y,z$)의 텐서곱 **16개**로 전개할 수 있다($\sigma_0 = I_s$, $\tau_0 = I_v$).

$$
H_{\mathrm{eff}}(X) = \sum_{i=0,x,y,z}\sum_{j=0,x,y,z} c_{ij}(X)\,\sigma_i \otimes \tau_j .
$$

- $c_{00}$ (1개): 4개 상태의 공통 에너지.
- $c_{i0}$ (3개, $i\neq 0$): 스핀 단독 항(제만 항 등).
- $c_{0j}$ (3개, $j\neq 0$): 밸리 단독 항($\Delta_{\mathrm{int}}$ 등).
- $c_{ij}$ (9개, $i, j\neq 0$): 스핀과 밸리에 동시에 작용하는 결합 연산자. 이 기저에서 에르미트 해밀토니안의 계수 $c_{ij}$는 실수다.

**두 가지 핵심 원칙:** 첫째, 16개 계수 $c_{ij}(X)$를 미시적 유도 없이 임의로 가정하거나(예: 무조건 $\lambda\sigma_x\otimes\tau_x$로 두기) 자유 함수로 놓는 것은 과학적 모델링이 아니라 미정의 파라미터화다. 둘째, 스핀이나 밸리의 기저 축을 바꾸면 연산자 모양도 함께 변하므로 **기저를 명시하지 않은 채 $\sigma_x\otimes\tau_x$ 같은 기호 자체에 보편적 물리 의미를 부여해서는 안 된다.**

### 결정적 기호 구분: $\tau_z$ vs $\tau_z^{\mathrm{eig}}$

기저 혼동을 막기 위해 밸리 파울리 행렬의 위첨자를 엄격히 구분한다.

- **$\tau_z$ (위첨자 없음):** 7장의 고정 bare-valley 기저 $\{|+z\rangle, |-z\rangle\}$에서 대각인 행렬($|+z\rangle\langle +z| - |-z\rangle\langle -z|$).
- **$\tau_z^{\mathrm{eig}}$ (위첨자 `eig`):** 대각화된 순간 밸리 고유기저 $\{|e\rangle, |g\rangle\}$에서 대각인 행렬($|e\rangle\langle e| - |g\rangle\langle g|$). 고정 bare-valley 기저로 되돌려 쓰면 $\tau_z^{\mathrm{eig}} = \cos\phi_v\,\tau_x - \sin\phi_v\,\tau_y$다.

### 실제 문헌 대조: Künne et al. (2024, SpinBus)의 $\sigma_z\otimes\tau_x$ 항은 스핀을 뒤집는가?

SpinBus 아키텍처 설계 연구(Künne et al., *Nat. Commun.* 2024, 식 (5))는 고정 bare-valley 기저에서 복소 밸리 결합($\Delta_x, \Delta_y$) 외에 스핀 $\sigma_z$에 곱해진 밸리 항($\kappa_x, \kappa_y$)을 도입했다. 관례적으로 생략되는 단위행렬 $I_s, I_v$를 모두 복원해 $4\times 4$ 텐서곱으로 적으면 다음과 같다(7장 규약과 비교하면 상단 우측 밸리 원소가 $\Delta_x - i\Delta_y$에 대응). [6]

$$
H_{\mathrm{SpinBus}} \supset
\frac{E_Z}{2}\,\sigma_z\otimes I_v
+ I_s\otimes(\Delta_x\tau_x + \Delta_y\tau_y)
+ \sigma_z\otimes(\kappa_x\tau_x + \kappa_y\tau_y).
$$

이해하기 쉽게 $x$ 성분만 남긴 경우($\Delta_x > 0, \Delta_y = \kappa_y = 0$)를 밸리 고유기저 $\{|e\rangle, |g\rangle\}$로 옮겨 보자. $\tau_x$가 대각 행렬 $\tau_z^{\mathrm{eig}}$로 바뀌면서 전체 해밀토니안이 완벽히 대각화된다.

$$
H_{\mathrm{SpinBus}}^{(\mathrm{eig})}
= \Delta_x\,(I_s\otimes\tau_z^{\mathrm{eig}})
+ \sigma_z\otimes\left(\frac{E_Z}{2}\,I_v + \kappa_x\,\tau_z^{\mathrm{eig}}\right) .
$$

이제 밸리 상태에 따라 $\tau_z^{\mathrm{eig}} = \pm 1$을 대입하면 물리적 정체가 한눈에 드러난다.

- **들뜬 밸리 $|e\rangle$ ($\tau_z^{\mathrm{eig}} = +1$):** 스핀 해밀토니안 $= (E_Z/2 + \kappa_x)\sigma_z \implies$ **제만 간격 $= E_Z + 2\kappa_x$**.
- **바닥 밸리 $|g\rangle$ ($\tau_z^{\mathrm{eig}} = -1$):** 스핀 해밀토니안 $= (E_Z/2 - \kappa_x)\sigma_z \implies$ **제만 간격 $= E_Z - 2\kappa_x$**.

즉, $\kappa_x\,\sigma_z\otimes\tau_x$ 항은 전자가 어느 밸리에 있느냐에 따라 스핀 제만 간격(실효 $g$-인자, 즉 세차 진동수)을 $4\kappa_x$만큼 다르게 만드는 **밸리 의존 스핀 분열(valley-dependent spin splitting)**이다. 스핀 연산자가 대각 행렬인 $\sigma_z$뿐이므로 $\langle\uparrow|\sigma_z|\downarrow\rangle = 0$이 되어 **스핀을 뒤집는 공명 행렬 원소 $M$은 정확히 0이다**(그림 11.4(a)). 심지어 $\boldsymbol\kappa$가 $\boldsymbol\Delta$와 나란하지 않아 밸리 고유기저에 $\sigma_z\otimes\tau_x^{\mathrm{eig}}$ 성분이 생기더라도, 스핀 쪽이 여전히 $\sigma_z$이므로 $M = 0$이다.

반대로 $M \neq 0$이 되어 공명 회피 교차 $2|M|$이 열리려면(그림 11.4(b)), $\lambda\,\sigma_x\otimes\tau_x^{\mathrm{eig}}$처럼 **스핀을 뒤집는 횡방향 스핀 연산자($\sigma_x, \sigma_y$)와 밸리를 바꾸는 연산자($\tau_x^{\mathrm{eig}}, \tau_y^{\mathrm{eig}}$)가 함께 들어 있어야 한다.** (실제 SpinBus 식 (5) 전체에는 이와 별도로 횡방향 스핀 항이 따로 포함된다.)

![**그림 11.4.** 종방향 결합과 횡방향 결합의 결정적 차이($E_Z = 50\,\mu\mathrm{eV}$). (a) 종방향 결합 $\kappa_x\,\sigma_z\otimes\tau_z^{\mathrm{eig}}$ ($\kappa_x = 2\,\mu\mathrm{eV}$)는 두 밸리의 제만 간격을 $E_Z \pm 2\kappa_x$로 바꾸지만 $M = 0$이므로 $E_{\mathrm{VS}} = 50\,\mu\mathrm{eV}$에서 회피 교차가 열리지 않고 그대로 교차한다. (b) 횡방향 결합 $\lambda\,\sigma_x\otimes\tau_x^{\mathrm{eig}}$ ($|M| = 2\,\mu\mathrm{eV}$)는 두 상태를 섞어 공명 갭 $2|M| = 4\,\mu\mathrm{eV}$를 연다.](figures/spinbus-vs-flipflop.png){#fig-spinbus-vs-flipflop}

**예제 11.3 (SpinBus 종방향 항의 4준위 에너지 확인).** $E_Z = 50\,\mu\mathrm{eV}$, $\Delta_x = 20\,\mu\mathrm{eV}$ ($E_{\mathrm{VS}} = 40\,\mu\mathrm{eV}$), $\kappa_x = 0.5\,\mu\mathrm{eV}$일 때 네 고유에너지는 다음과 같다.

- $|\uparrow, e\rangle$: $+25 + 20 + 0.5 = +45.5\,\mu\mathrm{eV}$, $\quad|\downarrow, e\rangle$: $-25 + 20 - 0.5 = -5.5\,\mu\mathrm{eV}$ $\implies$ 들뜬 밸리 제만 간격 $= 51.0\,\mu\mathrm{eV}$.
- $|\uparrow, g\rangle$: $+25 - 20 - 0.5 = +4.5\,\mu\mathrm{eV}$, $\quad|\downarrow, g\rangle$: $-25 - 20 + 0.5 = -44.5\,\mu\mathrm{eV}$ $\implies$ 바닥 밸리 제만 간격 $= 49.0\,\mu\mathrm{eV}$.

두 밸리의 제만 간격은 $2.0\,\mu\mathrm{eV}$($=4\kappa_x$)만큼 다르지만, $M = 0$이므로 $|\uparrow, g\rangle$와 $|\downarrow, e\rangle$ 사이에 스핀 반전 통로는 전혀 열리지 않는다.

### 동일 계면 무질서에 의한 상관관계 (독립 가정 주의)

7–8장의 복소 밸리 간 결합 $\Delta_{\mathrm{int}}(X)$, 11.3절의 밸리 간 쌍극자 모멘트와 공명 결합 $M(X)$, 그리고 방금 본 밸리 의존 $g$-인자 계수 $g_v(X)$($\kappa_x, \kappa_y$)는 같은 계면 단차와 합금 무질서에 함께 영향을 받을 수 있다. 자기장 기울기처럼 계면 외의 변수에도 의존할 수 있다. 따라서 시뮬레이션 모델을 만들 때 $\Delta_{\mathrm{int}}(X)$, $M(X)$, $g_v(X)$가 서로 통계적으로 완전히 독립된 난수라고 기본값으로 가정할 근거는 없다. 이들 사이의 정확한 결합 분포는 미시적 계산이나 소자 데이터로 제약해야 할 핵심 연구 과제다. [2, 3, 6]


## 11.6 정지 양자점의 공명 혼합과 스핀 이완 핫스폿 {#sec-static-hot-spot}

게이트 전압의 전기적 잡음이나 결정 격자 진동(포논)은 전자의 전하(위치 $\xi$)만 흔들 뿐, 전자의 스핀에는 직접 작용하지 못한다. 즉, 순수한 상태 사이에서는 $\langle\downarrow, g|H_{\mathrm{noise}}|\uparrow, g\rangle = 0$이어서 스핀이 쉽게 뒤집히지 않는다. 그런데도 정지한 실리콘 양자점에서 $E_Z \approx E_{\mathrm{VS}}$에 맞추면 스핀 수명 $T_1$이 크게 짧아지는 **스핀 이완 핫스폿(spin-relaxation hot spot)**이 관측된다(Yang et al., *Nat. Commun.* 2013; Huang & Hu, *PRB* 2014). [4, 5] 그 원리를 세 단계로 추적하자.

### 1단계 — 1차 섭동론에 의한 스핀–밸리 혼합

공명에서 어느 정도 떨어져 있을 때($|\delta_{\mathrm{eff}}| \gg |M|$), 비축퇴 1차 섭동론 $|n\rangle \simeq |n^{(0)}\rangle + \sum_{k\neq n}\frac{\langle k^{(0)}|V|n^{(0)}\rangle}{E_n^{(0)}-E_k^{(0)}}|k^{(0)}\rangle$을 $A = |\uparrow, g\rangle$, $B = |\downarrow, e\rangle$, $V = H_{\mathrm{sv}}^{\mathrm{proj}}$에 적용하자. $E_A - E_B = \delta_{\mathrm{eff}}$이고 $\langle B|H_{\mathrm{sv}}^{\mathrm{proj}}|A\rangle = M^*$이므로, 원래 $|\uparrow, g\rangle$에 가까웠던 실제 고유상태 $|\widetilde{\uparrow, g}\rangle$ 안에는 스핀이 이미 $\downarrow$로 뒤집힌 밸리 들뜬 성분 $|\downarrow, e\rangle$가 다음과 같이 섞여 들어온다.

$$
|i\rangle = |\widetilde{\uparrow, g}\rangle
\simeq |\uparrow, g\rangle + \frac{M^*}{\delta_{\mathrm{eff}}}\,|\downarrow, e\rangle .
$$

### 2단계 — 빠른 순수 밸리 이완 통로와 페르미 황금률

이제 전기적 잡음이나 포논($H_{\mathrm{env}} = \xi \otimes F$)이 가해졌을 때, 섞인 상태 $|i\rangle$에서 가장 낮은 절대 바닥 상태 $|f\rangle = |\downarrow, g\rangle$로 떨어지는 행렬 원소를 계산해 보자.

$$
\langle\downarrow, g\mid \xi \mid i\rangle
\simeq \underbrace{\langle\downarrow, g\mid \xi \mid\uparrow, g\rangle}_{=\,0\text{ (스핀 다름)}}
+ \frac{M^*}{\delta_{\mathrm{eff}}}\underbrace{\langle\downarrow, g\mid \xi \mid\downarrow, e\rangle}_{\neq\,0\text{ (같은 스핀, 순수 밸리 이완)}}.
$$

- **왜 $|\downarrow, e\rangle \to |\downarrow, g\rangle$ 순수 밸리 이완은 쉽게 일어나는가?** 두 상태의 스핀이 둘 다 $\downarrow$로 같아 스핀 조건을 완벽히 통과하고, 계면 거칠기에 의한 밸리 간 쌍극자 $\langle g|\xi|e\rangle \neq 0$이 포논·전기장 잡음과 직접 결합하기 때문이다.
- **4준위인데 스핀만 이완되고 밸리 이완은 안 되나?** 아니다! 이 모형에서 밸리 이완은 스핀을 직접 뒤집을 필요가 없다. 계면 행렬 원소와 환경 스펙트럼에 따라 스핀 이완보다 빠를 수 있다. 다만 스핀 큐비트 동작 시 전자는 이미 밸리 바닥 상태($|\uparrow, g\rangle$)에 놓여 있으므로 더 떨어질 밸리 바닥이 없으며, $|\uparrow, g\rangle$에 저장된 스핀 정보가 섞여 들어온 $|\downarrow, e\rangle$의 **빠른 밸리 이완 통로를 빌려와 붕괴**하는 것이다.
- **왜 $|\uparrow, g\rangle$ 성분이 99% 남아 있는 중첩 상태인데 결국 100% 바닥 상태 $|\downarrow, g\rangle$로 붕괴하는가?** 고립된 계에서는 곱상태로 준비했을 때 가역적 진동이 생길 수 있다. 혼합 고유상태로 준비하면 각 성분의 점유율은 일정하다. 환경 결합이 있고 $k_BT\ll E_i-E_f$라서 열적 재여기를 무시할 수 있으면 하향 이완을 관찰한다. 약한 환경 결합에서 단위 시간당 붕괴율 $\Gamma_1 = 1/T_1$은 **페르미 황금률(Fermi's Golden Rule)**로 주어진다. [4]

$$
\Gamma_{i\to f} = \frac{1}{T_1}
= \frac{2\pi}{\hbar}\left|\langle f\mid \xi \mid i\rangle\right|^2
\sum_\nu |\langle\nu|F|0\rangle|^2\,\delta_{\mathrm D}(E_i - E_f - E_\nu + E_0)
 .
$$

이 채널만 남기면 $\Gamma_{i\to f}\simeq w_B\,\Gamma_v(\omega_{if})$다. $\Gamma_v(\omega_{if})$는 같은 밸리 전이 행렬 원소를 실제 방출 주파수 $\omega_{if}=(E_i-E_f)/\hbar$의 환경 스펙트럼에 대입한 값이다. 결합을 끈 밸리 간격에서 따로 측정한 이완률과 같다고 두려면 스펙트럼이 해당 주파수 범위에서 거의 일정해야 한다. 이 조건과 일정한 하향 전이율을 가정하면 초기 고유상태의 점유율은 $e^{-t/T_1}$로 줄어든다.

### 3단계 — 공명에서의 핫스폿: 왜 가우시안 포락선을 곱할 필요가 없는가?

위 섭동식에서 대각 보정을 포함한 $\delta_{\mathrm{eff}}$가 0에 가까워지면 섭동론이 깨진다. 이때는 11.4절의 $H_{\mathrm{res}}$를 정확히 대각화해야 하며, 아래·위 두 고유가지에 포함된 $|\downarrow, e\rangle$의 정확한 가중치는 각각 $(1 + \delta_{\mathrm{eff}}/G)/2$와 $(1 - \delta_{\mathrm{eff}}/G)/2$다($G = \sqrt{\delta_{\mathrm{eff}}^2 + 4|M|^2}$). 공명점($\delta_{\mathrm{eff}} = 0$)에서 $M\ne0$이면 각 고유가지의 가중치가 $1/2$다. 한 밸리 이완 채널이 지배하고 환경 스펙트럼이 거의 평탄하다고 둔 모형에서는 $\Gamma_1\simeq\Gamma_v/2$가 된다(그림 11.5(c)). 한쪽에서 공명을 지나며 같은 에너지 가지를 계속 추적하면 그 성격은 스핀에서 밸리로 바뀐다.

즉, **핫스폿은 일정한 결합 $M$ 아래에서 두 준위가 가까워져(에너지 분모가 줄어들어) 혼합 가중치가 공명 부근에 집중되면서 자연스럽게 생기는 현상**이지, 해밀토니안의 결합 항 $M$ 자체에 인위적으로 가우시안(Gaussian) 종 모양 함수를 곱해서 만드는 현상이 아니다. [4]

![**그림 11.5.** (a) 디튜닝 $\delta_{\mathrm{eff}}/|M|$에 따른 두 고유가지 내부의 $|\downarrow,e\rangle$ 정확한 가중치. 공명에서 정확히 $0.5$로 교차한다. (b) $M$에 의한 스핀–밸리 혼합과 포논 방출을 통한 빠른 밸리 이완 통로($\Gamma_v$). (c) 각 디튜닝에서 스핀 성격이 큰 가지를 골랐을 때 단일 채널·평탄 스펙트럼 모형의 스핀 이완률 $\Gamma_1 / \Gamma_v$의 핫스폿 피크. 멀리서는 1차 섭동 $(|M|/\delta_{\mathrm{eff}})^2$(갈색 파선)과 일치하고, 공명에서는 정확 대각화(청록색 실선)에 의해 $1/2$로 포화된다.](figures/mixing-and-relaxation.png){#fig-mixing-and-relaxation}

> **단일 전자의 양자 도약 vs 블로흐 구의 $e^{-t/T_1}$ 감쇠:** 개별 전자 1개만 보면 고전적인 팽이처럼 에너지를 조금씩 흘리며 서서히 고개를 숙이는 것이 아니라, 무작위한 시각에 에너지 $E_Z$짜리 포논 1개를 방출하며 순간적으로 바닥 상태 $|\downarrow, g\rangle$로 **양자 도약(quantum jump)**한다. 우리가 블로흐 구에서 보는 $e^{-t/T_1}$ 지수 감쇠는 **같은 실험을 수천 번 반복해 평균 낸 앙상블 밀도 행렬 $\rho(t)$의 블로흐 벡터 궤적**이다. 극저온에서 순수 $|\uparrow\rangle$($z=+1$)로 출발하면 아직 도약하지 않은 비율 $e^{-t/T_1}$과 이미 바닥으로 도약한 비율 $1 - e^{-t/T_1}$이 섞여 $z(t) = 2e^{-t/T_1} - 1$이 된다. 따라서 앙상블 블로흐 벡터는 구 표면을 타고 내려오지 않고 **구 안쪽(혼합 상태, 반지름 $< 1$)으로 파고들어** $t = T_1 \ln 2$에서 원점($z = 0$, 최대 혼합 상태)을 통과한 뒤, $t \gg T_1$에서 비로소 남극($z = -1$, 순수 바닥 상태)에 도달한다.

**예제 11.4 (정지 양자점 핫스폿에서 $T_1$ 급락 수치 계산).** $|M| = 0.40\,\mu\mathrm{eV}$, 해당 방출 주파수 범위에서 밸리 이완률이 일정하다고 두고 $\Gamma_v = 1.0\times 10^8\,\mathrm{s}^{-1}$($T_{1,v} = 10\,\mathrm{ns}$)인 양자점에서 디튜닝 $\delta_{\mathrm{eff}}$를 줄여 공명에 접근할 때의 $|\downarrow, e\rangle$ 가중치와 유효 스핀 이완 시간 $T_1 \approx (w_B \Gamma_v)^{-1}$를 비교해 보자.

| 디튜닝 $\delta_{\mathrm{eff}}$ | 고유 간격 $G$ | 1차 섭동 $(|M|/\delta_{\mathrm{eff}})^2$ | 정확한 가중치 $w_B$ | 유효 스핀 수명 $T_1$ |
|---:|---:|---:|---:|---:|
| $8.0\,\mu\mathrm{eV}$ | $8.04\,\mu\mathrm{eV}$ | $0.250\%$ | $0.248\%$ | $4030\,\mathrm{ns}$ ($4.0\,\mu\mathrm{s}$) |
| $2.0\,\mu\mathrm{eV}$ | $2.15\,\mu\mathrm{eV}$ | $4.00\%$ | $3.58\%$ | $280\,\mathrm{ns}$ |
| $0.4\,\mu\mathrm{eV}$ | $0.89\,\mu\mathrm{eV}$ | $100\%$ (붕괴) | $27.6\%$ | $36.2\,\mathrm{ns}$ |
| $0.0\,\mu\mathrm{eV}$ (공명) | $0.80\,\mu\mathrm{eV}$ | $\infty$ (붕괴) | $50.0\%$ | $20.0\,\mathrm{ns}$ |

이 모형의 특성 시간은 디튜닝 $8.0\,\mu\mathrm{eV}$에서 약 $4\,\mu\mathrm{s}$, 공명에서 $20\,\mathrm{ns}$로 약 200배 짧아진다. $T_1$이 지난 시점의 초기 상태 점유율은 약 $37\%$다.

12장에서는 지금까지 정지한 양자점에서 구한 이 공명 블록 $H_{\mathrm{res}}$와 결합 $M$을 **실공간을 이동하는 컨베이어 양자점**에 적용해, 저간격 포켓 양옆에 생기는 두 번의 공명 통과와 그 사이의 위상 간섭을 정량적으로 계산한다.


## 이해 확인 (개념 점검)

1. 투영된 스핀–밸리 결합 $H_{\mathrm{sv}}^{\mathrm{proj}}$를 미시적 유도 없이 바로 $\lambda\,\sigma_x\otimes\tau_x$로 가정하면 어떤 두 가지 과학적 문제가 생기는가?
2. Künne 등(2024)의 SpinBus 해밀토니안에 나오는 $\kappa_x\,\sigma_z\otimes\tau_x$ 항은 밸리 의존 스핀 분열을 만든다. 이 항이 공명 지점 $E_Z = E_{\mathrm{VS}}$에서 스핀–밸리 반전(flip-flop) 회피 교차를 열어 주는가?
3. 계면 거칠기(단차)는 $\Delta_{\mathrm{int}}$만 만들고, 마이크로자석의 자기장 기울기 $b_\perp$는 그와 무관하게 독립적인 스핀–밸리 결합 $M$을 만든다고 볼 수 있는가?
4. 정지 양자점의 스핀 이완 핫스폿에서 결합 $M$ 자체에 가우시안(Gaussian) 공명 함수를 곱하지 않아도 이완률이 뾰족하게 치솟는 이유는 무엇인가?

**1번 해설.** 첫째, 미시적 상호작용(고유 SOC, 자기장 기울기 $\times$ 밸리 간 쌍극자 등)의 투영 없이 임의 계수를 붙이는 것은 물리적 근거가 없는 미정의 파라미터화다. 둘째, 연산자 형태는 스핀·밸리 기저 축의 선택에 의존하므로 기저를 명시하지 않은 기호 $\sigma_x\otimes\tau_x$ 자체에는 보편적 물리 의미가 없다.

**2번 해설.** 아니다. 밸리 고유기저로 옮기면 $\kappa_x\,\sigma_z\otimes\tau_z^{\mathrm{eig}}$가 되어 두 밸리의 제만 간격(세차 속도)을 $E_Z \pm 2\kappa_x$로 바꿀 뿐, 스핀 연산자가 대각 행렬 $\sigma_z$이므로 $\langle\uparrow|\sigma_z|\downarrow\rangle = 0$이 되어 스핀 반전 행렬 원소 $M$은 정확히 0이다.

**3번 해설.** 아니다. 횡방향 자기장 기울기 항이 만드는 합성 SOC 결합은 $M_{\mathrm{syn}} = \frac{g\mu_B}{2}b_\perp \langle g|\xi|e\rangle$처럼 계면 구조가 결정하는 밸리 간 위치 행렬원소(쌍극자 모멘트)와 곱셈으로 묶여 있다. 평평한 계면에서 $\langle g|\xi|e\rangle = 0$이면 자기장 기울기가 아무리 커도 이 경로의 결합은 0이 되며, 동일 계면 무질서가 $\Delta_{\mathrm{int}}$, $M$, $g_v$를 함께 바꾼다.

**4번 해설.** 스핀–밸리 혼합 비율이 에너지 차이 분모 $\delta_{\mathrm{eff}} = E_Z - E_{\mathrm{VS}}$에 반비례하기 때문이다. 결합 $M$이 일정해도 공명에 가까워지면 분모가 작아지며 정확한 $|\downarrow, e\rangle$ 혼합 가중치가 $50\%$까지 치솟고, 그 결과 빠른 순수 밸리 이완 통로가 열리면서 자연스럽게 뾰족한 핫스폿 피크가 형성된다.

## 계산 연습 문제

**문제 1 (가상 궤도 경로의 부호 간섭과 궤도 장벽 효과).** 11.2절의 2단계 가상 과정에서 직접 행렬 원소는 0이고, 분모가 모두 $E - E_q = -1000\,\mu\mathrm{eV}$인 두 중간 상태 경로의 분자 곱이 각각 $+400\,(\mu\mathrm{eV})^2$와 $-300\,(\mu\mathrm{eV})^2$이다.
(a) 두 경로를 합한 유효 결합 $M$과 공명 최소 간격 $2|M|$을 구하라.
(b) 만약 게이트 구속을 더 강하게 조여 궤도 에너지 간격이 2배($E - E_q = -2000\,\mu\mathrm{eV}$)가 되었고 두 분자 곱은 그대로라면, 유효 결합 $M$과 공명 간격은 각각 어떻게 변하는가?

**문제 2 (합성 SOC와 고유 SOC의 상쇄 조건).** 어떤 양자점에서 밸리 간 위치 행렬원소가 $\langle g|\xi|e\rangle = 1.5\,\mathrm{nm}$이고, 고유 스핀–궤도 결합에 의한 공명 행렬 원소가 $M_{\mathrm{SOC}} = -40\,\mathrm{neV}$이다($g = 2$, $\mu_B = 57.88\,\mu\mathrm{eV/T}$).
(a) 횡방향 자기장 기울기 $b_\perp = 0.80\,\mathrm{mT/nm}$일 때 합성 SOC 기여 $M_{\mathrm{syn}}$, 총 결합 $|M_{\mathrm{tot}}| = |M_{\mathrm{syn}} + M_{\mathrm{SOC}}|$, 그리고 공명 간격 $2|M_{\mathrm{tot}}|$을 각각 구하라.
(b) 두 경로가 완전히 상쇄 간섭을 일으켜 $M_{\mathrm{tot}} = 0$이 되게 하는 횡방향 자기장 기울기 $b_\perp$ ($\mathrm{mT/nm}$)는 얼마인가?

**문제 3 (대각 보정 $w_{22}, w_{33}$에 의한 공명 이동과 복소 결합 $M$).** 11.4절의 $4\times 4$ 해밀토니안에서 $E_Z = 50\,\mu\mathrm{eV}$, $E_{\mathrm{VS}} = 48\,\mu\mathrm{eV}$이고, 대각 보정이 $w_{22} = -0.5\,\mu\mathrm{eV}$, $w_{33} = +0.5\,\mu\mathrm{eV}$, 공명 결합 원소가 $M = (0.6 + 0.8i)\,\mu\mathrm{eV}$이다.
(a) 유효 디튜닝 $\delta_{\mathrm{eff}}$와 두 공명 고유상태 사이의 에너지 간격 $G$를 구하라.
(b) $E_Z$와 $w_{22}, w_{33}$이 고정되어 있을 때, 정확한 공명($\delta_{\mathrm{eff}} = 0$)이 일어나는 $E_{\mathrm{VS}}$ 값과 그때의 최소 간격은 얼마인가?

**문제 4 (SpinBus 종방향 항의 제만 주파수 차이).** 11.5절의 단순화된 SpinBus 모형에서 $E_Z = 40\,\mu\mathrm{eV}$이고 종방향 밸리–스핀 계수가 $\kappa_x = 0.020\,\mu\mathrm{eV}$ ($20\,\mathrm{neV}$)이다.
(a) 들뜬 밸리 $|e\rangle$와 바닥 밸리 $|g\rangle$의 제만 에너지 간격 $E_Z^{(e)}, E_Z^{(g)}$와 그 차이 $\Delta E_Z = E_Z^{(e)} - E_Z^{(g)}$를 구하라.
(b) 플랑크 상수 $h = 2\pi\hbar \simeq 4.136\,\mu\mathrm{eV\cdot ns}$를 이용해 두 밸리 사이의 스핀 라모어 진동수 차이 $\Delta f_Z = \Delta E_Z / h$를 MHz 단위로 계산하라.

**문제 5 (약한 혼합과 공명 핫스폿의 이완률 비율).** $|M| = 0.40\,\mu\mathrm{eV}$인 정지 양자점에서 디튜닝이 $\delta_{\mathrm{eff}} = 8.0\,\mu\mathrm{eV}$일 때와 공명 $\delta_{\mathrm{eff}} = 0$일 때를 비교한다.
(a) $\delta_{\mathrm{eff}} = 8.0\,\mu\mathrm{eV}$에서 $|\uparrow, g\rangle$에 가까운 고유상태 속 $|\downarrow, e\rangle$ 점유율을 1차 섭동론과 정확한 2준위 공식으로 각각 구하라.
(b) 단일 밸리 이완 채널이 지배하고 두 방출 주파수에서 환경 스펙트럼이 거의 같다고 가정할 때, 공명 핫스폿에서의 스핀 이완률 $\Gamma_1(\delta_{\mathrm{eff}}=0)$은 $\delta_{\mathrm{eff}} = 8.0\,\mu\mathrm{eV}$일 때의 약 몇 배인가?

**문제 6 (앙상블 $T_1$ 감쇠와 블로흐 구 순수도 변화).** 극저온 정지 양자점에서 순수 들뜬 스핀 상태 $|\uparrow\rangle$($z(0) = +1$)로 출발해 $T_1$ 이완만 겪을 때, 앙상블 평균 블로흐 벡터의 $z$성분은 $z(t) = 2e^{-t/T_1} - 1$이고 밀도 행렬의 순수도는 $\operatorname{Tr}(\rho^2) = \frac{1 + z(t)^2}{2}$다.
(a) 앙상블이 블로흐 구 정중앙 원점($z = 0$, 최대 혼합 상태)을 통과하는 시각 $t$와 그때의 순수도를 구하라.
(b) $t = T_1$인 시각의 $z(T_1)$와 순수도 $\operatorname{Tr}(\rho^2)$를 계산하라.


### 계산 연습 문제 풀이

**문제 1 풀이.**

(a) 두 가상 경로의 진폭을 각각 계산해 더한다.
$$
M = \frac{+400}{-1000} + \frac{-300}{-1000} = -0.40 + 0.30 = -0.10\,\mu\mathrm{eV}.
$$
따라서 공명 최소 간격은 $2|M| = 0.20\,\mu\mathrm{eV}$다.

(b) 분모가 $-2000\,\mu\mathrm{eV}$로 2배 커지면 각 경로의 진폭이 절반이 되어 $M = -0.20 + 0.15 = -0.05\,\mu\mathrm{eV}$, 공명 최소 간격은 $2|M| = 0.10\,\mu\mathrm{eV}$로 절반으로 줄어든다.

**문제 2 풀이.**

(a) $g\mu_B/2 = 57.88\,\mu\mathrm{eV/T}$이므로 $b_\perp = 0.80\times 10^{-3}\,\mathrm{T/nm}$를 대입하면:
$$
M_{\mathrm{syn}} = 57.88 \times (0.80\times 10^{-3}) \times 1.5 \simeq 0.06946\,\mu\mathrm{eV} = +69.5\,\mathrm{neV}.
$$
고유 SOC($-40\,\mathrm{neV}$)와 합하면 $M_{\mathrm{tot}} = 69.5 - 40.0 = +29.5\,\mathrm{neV}$이고 공명 간격은 $2|M_{\mathrm{tot}}| \simeq 58.9\,\mathrm{neV}$다.

(b) 완전 상쇄 조건 $M_{\mathrm{syn}} = +40\,\mathrm{neV} = 0.040\,\mu\mathrm{eV}$를 풀면:
$$
b_\perp = \frac{0.040\,\mu\mathrm{eV}}{57.88\,\mu\mathrm{eV/T} \times 1.5\,\mathrm{nm}}
\simeq 4.61 \times 10^{-4}\,\mathrm{T/nm} = 0.461\,\mathrm{mT/nm}.
$$

**문제 3 풀이.**

(a) bare 디튜닝은 $\delta = E_Z - E_{\mathrm{VS}} = 50 - 48 = +2.0\,\mu\mathrm{eV}$이고, 대각 보정을 반영하면:
$$
\delta_{\mathrm{eff}} = \delta + w_{22} - w_{33} = 2.0 + (-0.5 - 0.5) = +1.0\,\mu\mathrm{eV}.
$$
결합 크기가 $|M| = \sqrt{0.6^2 + 0.8^2} = 1.0\,\mu\mathrm{eV}$이므로 고유 간격은 $G = \sqrt{1.0^2 + 4(1.0)^2} = \sqrt{5} \simeq 2.24\,\mu\mathrm{eV}$다.

(b) $\delta_{\mathrm{eff}} = E_Z - E_{\mathrm{VS}} - 1.0 = 0 \implies E_{\mathrm{VS}} = 49.0\,\mu\mathrm{eV}$에서 정확한 공명이 일어나며, 최소 간격은 $2|M| = 2.0\,\mu\mathrm{eV}$다.

**문제 4 풀이.**

(a) $E_Z^{(e)} = E_Z + 2\kappa_x = 40.04\,\mu\mathrm{eV}$, $E_Z^{(g)} = E_Z - 2\kappa_x = 39.96\,\mu\mathrm{eV}$다. 두 밸리 사이의 제만 간격 차이는 $\Delta E_Z = 4\kappa_x = 0.080\,\mu\mathrm{eV}$ ($80\,\mathrm{neV}$)다.

(b) 라모어 진동수 차이는 다음과 같다.
$$
\Delta f_Z = \frac{0.080\,\mu\mathrm{eV}}{4.136\,\mu\mathrm{eV\cdot ns}} \simeq 0.0193\,\mathrm{GHz} = 19.3\,\mathrm{MHz}.
$$
(전자가 들뜬 밸리에 불과 $26\,\mathrm{ns}$만 머물러도 두 밸리 경로 사이에 $\pi$($180^\circ$)의 스핀 위상차가 벌어질 만큼 큰 차이다.)

**문제 5 풀이.**

(a) 1차 섭동론에서 점유율은 $(|M|/\delta_{\mathrm{eff}})^2 = (0.40/8.0)^2 = 0.05^2 = 0.0025$ ($0.250\%$)다. 정확한 2준위 공식($\delta_{\mathrm{eff}} > 0$이므로 위쪽 가지가 $|\uparrow, g\rangle$에 가까움)은:
$$
w_B = \frac{1}{2}\!\left(1 - \frac{8.0}{\sqrt{8.0^2 + 4(0.40)^2}}\right) \simeq 0.00248\;(0.248\%).
$$

(b) 공명에서는 $w_B = 0.500$ ($50\%$)이므로 같은 밸리 이완률을 적용하는 단일 채널 모형에서 이완률 비는 $0.500 / 0.00248 \simeq 201.5$배(약 200배 증가)다.

**문제 6 풀이.**

(a) $z(t) = 2e^{-t/T_1} - 1 = 0 \implies e^{-t/T_1} = 1/2 \implies t = T_1 \ln 2 \simeq 0.693\,T_1$. 이때 순수도는 $\operatorname{Tr}(\rho^2) = (1 + 0)/2 = 0.500$으로 2준위계의 최솟값(최대 혼합 상태)을 찍는다.

(b) $t = T_1$에서 $z(T_1) = 2e^{-1} - 1 \simeq -0.264$이며, 순수도는 $\operatorname{Tr}(\rho^2) = (1 + (-0.264)^2)/2 \simeq 0.535$로 남극을 향해 다시 순수해지기 시작한다.

### 참고문헌

1. P.-O. Löwdin, *Journal of Chemical Physics* **19**, 1396–1401 (1951). 부분공간 투영과 유효 해밀토니안. [DOI](https://doi.org/10.1063/1.1748067)
2. A. Hosseinkhani and G. Burkard, *Physical Review B* **104**, 085309 (2021). 계면 단차, 밸리 간 쌍극자 모멘트와 스핀–밸리 혼합. [DOI](https://doi.org/10.1103/PhysRevB.104.085309)
3. A. Hosseinkhani and G. Burkard, *Physical Review B* **106**, 075415 (2022). 자기장 기울기 유도 합성 SOC와 고유 SOC 간섭. [DOI](https://doi.org/10.1103/PhysRevB.106.075415)
4. P. Huang and X. Hu, *Physical Review B* **90**, 235315 (2014). 스핀–밸리 혼합과 전기적 잡음에 의한 스핀 이완 핫스폿. [DOI](https://doi.org/10.1103/PhysRevB.90.235315)
5. C. H. Yang et al., *Nature Communications* **4**, 2069 (2013). 실리콘 양자점의 밸리 간격 조절과 스핀 이완 핫스폿 실험. [DOI](https://doi.org/10.1038/ncomms3069)
6. M. Künne et al., *Nature Communications* **15**, 4977 (2024). SpinBus 유효 해밀토니안과 밸리 의존 스핀 분열, 식 (5). [DOI](https://doi.org/10.1038/s41467-024-49182-4)
7. T. Salamone et al., *Physical Review B* **113**, 115304 (2026). 2-band $\mathbf k\cdot\mathbf p$ 모델과 밸리 간 쌍극자 행렬원소 계산. [DOI](https://doi.org/10.1103/vhwf-qbnc)
