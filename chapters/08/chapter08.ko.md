---
title: "무질서를 지나는 양자점"
lang: ko-KR
footer: "실리콘 양자점과 스핀 큐비트  /  8장"
---

# 8장. 무질서를 지나는 양자점

7장에서는 원자층 계단 하나만 있어도 양자점의 수평 이동에 따라 밸리 간 결합 $\Delta_{\mathrm{int}}$의 크기와 위상이 크게 바뀔 수 있음을 보았다. 이제 한 걸음 더 들어가 보자. 계면의 평균 높이가 평탄하게 유지되는 구역에서도 SiGe 장벽층 안의 Ge 원자들은 결정 격자 자리에 무작위로 섞여 있다. 양자점이 이 합금 위를 스쳐 지나갈 때, 인접한 두 위치의 결합값은 서로 얼마나 비슷할까? 그리고 실공간을 직선으로 달리는 양자점이 복소평면 위에서는 어떤 궤적을 그리며, 밸리의 양자화 축은 어떻게 돌아갈까?

## 8.1 평균 조성이 같아도 원자 배열은 다르다 {#sec-alloy-disorder}

SiGe 장벽층의 평균 Ge 조성을 30%로 맞추어 성장했다고 하자. 시료 전체를 넓게 보면 Ge 비율은 30%에 매우 가깝다. 하지만 개별 양자점의 전자 포락선이 덮는 수십 나노미터 구역 안에서는 우연히 Ge 원자가 평균보다 몇십 개 더 많을 수도 있고 적을 수도 있다. 같은 원자층의 바로 옆 구역에서도 그 배치는 달라진다. 이처럼 **어느 격자 자리를 Si 원자가 차지하고 어느 자리를 Ge 원자가 차지하는지에 따라 생기는 미시적 편차**를 **합금 무질서(alloy disorder)**라고 부른다.

셔틀링 도중 양자점은 고정된 결정 격자 위를 지나간다. 따라서 같은 게이트 조건으로 같은 경로를 다시 지나면 같은 원자 배열을 그대로 다시 만난다. Losert 등(2024)은 위치 $\mathbf R = (X, Y)$에서의 복소 밸리 간 결합을 이상적인 평균 조성이 만드는 **결정론적 성분 $\Delta_0$**와, 실제 원자 배열이 평균에서 벗어나 만드는 **무질서 보정 $\delta\Delta$**의 합으로 나누어 다룬다. [1]

$$
\Delta_{\mathrm{int}}(\mathbf R) = \Delta_0(\mathbf R) + \delta\Delta(\mathbf R).
$$

특정 소자의 원자 배치가 완벽히 알려져 있다면 $\delta\Delta(\mathbf R)$도 확정된 함수다. 그럼에도 통계 모형을 쓰는 이유는 원자 하나하나의 3차원 위치를 실험으로 알 수 없기 때문이다. 가능한 모든 무작위 원자 배열에 대해 앙상블 평균을 내면 $\langle \delta\Delta \rangle = 0$이지만, **평균은 같은 게이트 조건에서 가능한 여러 원자 배치에 대해 낸 값이다. 평균이 0이라고 해서 개별 위치의 $\delta\Delta(\mathbf R)$가 0인 것은 아니다.** 특히 계면이 완만하게 퍼져 있어 결정론적 성분 $|\Delta_0|$이 작을 때는 무질서 성분 $\delta\Delta$가 전체 결합을 좌우하는 **무질서 지배 영역(disorder-dominated regime)**에 들어간다. [1]

**예제 8.1 (복소수 덧셈으로 보는 $\Delta_0$와 $\delta\Delta$의 간섭).** 어떤 양자우물에서 결정론적 평균 결합이 $\Delta_0 = 10\,\mu\mathrm{eV}$이고, 합금 무질서 보정의 크기가 $|\delta\Delta| = 6\,\mu\mathrm{eV}$라고 하자. 보정이 복소평면에서 어느 방향을 가리키느냐에 따라 결과는 크게 달라진다.

- **보강 방향 ($\delta\Delta = +6\,\mu\mathrm{eV}$):** $\Delta_{\mathrm{int}} = 16\,\mu\mathrm{eV} \implies E_{\mathrm{VS}} = 32\,\mu\mathrm{eV}$.
- **직교 방향 ($\delta\Delta = +6i\,\mu\mathrm{eV}$):** $\Delta_{\mathrm{int}} = (10 + 6i)\,\mu\mathrm{eV} \implies |\Delta_{\mathrm{int}}| = \sqrt{136} \simeq 11.66\,\mu\mathrm{eV}$, $E_{\mathrm{VS}} \simeq 23.3\,\mu\mathrm{eV}$.
- **상쇄 방향 ($\delta\Delta = -6\,\mu\mathrm{eV}$):** $\Delta_{\mathrm{int}} = 4\,\mu\mathrm{eV} \implies E_{\mathrm{VS}} = 8\,\mu\mathrm{eV}$.
- 완전 상쇄에는 같은 크기와 반대 방향이 모두 필요하다. 이 예에서 $\delta\Delta=-10\,\mu\mathrm{eV}$이면 $E_{\mathrm{VS}}=0$이다. 실제 무질서 경로에서는 원점 근처를 지나 작은 양의 간격을 만나는 경우도 생각해야 한다.

### 전자 하나의 파동함수는 어떻게 수십만 개의 격자 자리에 걸치는가?

처음 양자점을 접할 때 흔히 드는 의문이 있다. *"전자 자체는 원자보다 훨씬 작은 점입자인데, 어떻게 전자 하나의 파동함수가 원자 수십만 개를 덮을 수 있는가?"* 그 답은 **자유 수소 원자 속 전자와 반도체 전도대 양자점 속 전자의 구속 세기 차이**에 있다.

- **무엇이 퍼져 있는가?** 이 예에서 크기를 재는 대상은 전자의 위치 확률분포다. 전자가 검출될 위치를 여러 번 기록하면 $|F(\mathbf r)|^2$로 근사하는 포락선의 분포가 드러난다. 7.2절의 블로흐 인자를 포함하면 원자 척도의 구조도 생긴다.
- **수소 원자.** 바닥 상태의 크기를 나타내는 보어 반지름은 약 $0.053\,\mathrm{nm}$다. 이 길이는 파동함수가 감소하는 척도이며, 확률이 갑자기 0이 되는 경계를 뜻하지 않는다.
- **Si/SiGe 양자점.** 게이트가 만드는 완만한 퍼텐셜이 전도대 전자를 가둔다. 포물선 우물에서 전자를 더 좁게 가두면 운동에너지가 커지고, 더 넓게 퍼뜨리면 퍼텐셜 에너지가 커진다. 두 효과가 정하는 길이 척도가 $\ell_0=\sqrt{\hbar/(m_t^*\omega)}$다. 예를 들어 궤도 간격 $\hbar\omega$가 $1\text{--}3\,\mathrm{meV}$이면 $\ell_0$는 약 $12\text{--}20\,\mathrm{nm}$다.

**예제 8.2 (양자점 파동함수 크기와 포함된 원자 수 어림하기).** Si 양자점의 수평 궤도 구속 에너지가 $\hbar\omega = 2.0\,\mathrm{meV}$라고 하자 ($m_t^* = 0.19\,m_0$).

1. 수평 조화진동자 길이 척도는 다음과 같다.
$$
\ell_0 = \sqrt{\frac{\hbar}{m_t^* \omega}} = \sqrt{\frac{\hbar^2}{m_t^* (\hbar\omega)}} \simeq 14.16\,\mathrm{nm}.
$$
따라서 이 예에서 대표적인 가로·세로 폭으로 $2\ell_0\simeq28.3\,\mathrm{nm}$를 쓸 수 있다. 가우스 포락선은 이 폭 밖으로도 이어진다.
2. 포락선이 주로 퍼진 영역을 가로 $30\,\mathrm{nm}$, 세로 $30\,\mathrm{nm}$, 양자우물 두께 $8\,\mathrm{nm}$의 상자로 어림하면 부피는 $7200\,\mathrm{nm}^3$다. 실리콘 결정의 원자 자리 밀도는 약 $50\,\mathrm{nm}^{-3}$이므로 [3], 이 상자에 들어 있는 격자 자리 수는 약
$$
30 \times 30 \times 8 \times 50 \simeq 3.6 \times 10^5\text{ 개}.
$$
이 수는 포락선이 퍼지는 규모를 알아보기 위한 어림값이다. 밸리 결합 적분에서는 원자마다 포락선의 확률 가중치와 높이에 따른 복소 위상 인자가 달라 각 자리의 기여가 달라진다.

## 8.2 가까운 두 양자점 위치는 같은 원자를 본다 {#sec-spatial-correlation}

합금 무질서 모형에서는 원자 자리마다 Si와 Ge 중 어느 원자가 들어가는지 확률로 정한다. 잘게 나눈 실공간 격자의 각 위치에도 밸리 결합 난수를 독립적으로 넣어도 될까? 여기서는 **원자 자리**와 **양자점의 중심 위치**를 구별해야 한다.

양자점 중심을 $1\,\mathrm{nm}$ 옆으로 옮겨도 폭이 수십 nm인 포락선 두 개는 크게 겹친다. 밸리 결합을 두 번 계산할 때 같은 원자 자리가 비슷한 가중치로 두 적분에 들어간다는 뜻이다. 그래서 양자점 위치가 가까우면 결합값도 통계적으로 비슷해진다. 그림 8.1(a)의 음영은 두 확률밀도가 공유하는 가중치를 보여 준다.

![**그림 8.1.** (a) 인접한 두 위치 A와 B에 놓인 양자점의 수평 확률밀도. 음영으로 칠한 겹침 영역의 원자들은 두 위치의 밸리 결합 적분에 공통으로 들어간다. (b) 두 위치 사이 거리 $\delta x / a_x$에 따른 가우스 상관계수 감쇠. $\delta x = a_x$에서 약 0.61, $2a_x$에서 0.14, $3a_x$에서 0.01로 줄어든다.](figures/spatial-correlation.png){#fig-spatial-correlation}

이처럼 "두 위치가 가까울수록 물리량이 서로 비슷하게 연결되는 성질"을 **공간 상관(spatial correlation)**이라 하며, 통계적으로는 **공분산(covariance)**으로 정량화한다. 복소 결합의 실수부와 허수부를 각각 $\Delta_R(\mathbf R)$, $\Delta_I(\mathbf R)$라 하자.

**왜 실수부와 허수부의 공분산을 따로 보는가?** 7.4절의 결합 적분식에 오일러 공식 $e^{-2ik_0 z} = \cos(2k_0 z) - i\sin(2k_0 z)$를 대입하면 이유가 분명해진다.

$$
\Delta_R(\mathbf R) \simeq \int d^3r\; \cos(2k_0 z)\,U_{\mathrm{qw}}(\mathbf r)\,|F_{\mathbf R}(\mathbf r)|^2,
\qquad
\Delta_I(\mathbf R) \simeq -\int d^3r\; \sin(2k_0 z)\,U_{\mathrm{qw}}(\mathbf r)\,|F_{\mathbf R}(\mathbf r)|^2.
$$

실수부와 허수부는 같은 퍼텐셜에 각각 코사인과 마이너스 사인 가중치를 곱해 얻는다. 두 적분에 공통 포락선이 들어가므로 두 성분 모두 가까운 위치끼리 상관될 수 있다. 두 성분 사이의 독립성과 동일한 분산은 아래 Losert 모형에서 채택한 별도의 근사다. 예를 들어 실수부의 공분산은 위치 A에서 실수부가 평균보다 클 때 위치 B에서도 평균보다 큰 경향이 얼마나 있는지 나타낸다.

### Losert 무질서 모형의 공간 공분산 식

Losert 등(2024)의 무질서 지배 영역(disorder-dominated regime) 모형에서는 $\Delta_R$과 $\Delta_I$를 평균 0, 분산 $\sigma_\Delta^2/2$인 서로 독립적인 가우스 확률장(Gaussian random field)으로 두고, 두 위치 차이 $\delta\mathbf R = (\delta x, \delta y)$에 대한 공분산을 다음과 같이 모델링한다. [1, 식 (6)]

$$
\operatorname{Cov}\bigl(\Delta_R(\mathbf R), \Delta_R(\mathbf R + \delta\mathbf R)\bigr)
= \operatorname{Cov}\bigl(\Delta_I(\mathbf R), \Delta_I(\mathbf R + \delta\mathbf R)\bigr)
= \frac{\sigma_\Delta^2}{2}
\exp\!\left[-\frac{\delta x^2}{2a_x^2} - \frac{\delta y^2}{2a_y^2}\right].
$$

$a_x, a_y$는 두 방향의 공간 상관 척도다. 아래 비교는 $x$ 방향으로만 움직인 경우($\delta y=0$)다.

- **거의 안 움직였을 때 ($\delta x \ll a_x$):** 지수함수가 $1$에 가까워 공분산이 최대값 $\sigma_\Delta^2/2$에 머무르며 두 위치의 결합값이 거의 같다.
- **양자점 크기보다 훨씬 멀리 갔을 때 ($\delta x \gg a_x$):** 포락선 겹침이 줄어 공분산이 $0$에 가까워진다. 가우스 모형에서는 두 위치의 값이 거의 독립적으로 행동한다.
- **적용 범위 주의:** 이 가우스 공분산 식은 Losert 등이 **무질서 지배 영역의 가우스 포락선**에 대해 채택한 통계 모형이다. 모든 Si/SiGe 시료와 비대칭 게이트 구조에 예외 없이 성립하는 보편 법칙으로 확정된 것은 아니므로, 소자 형상이나 계면 단차가 지배적일 때는 별도 검토가 필요하다. [1]

![**그림 8.2.** $200\,\mathrm{nm}$ 직선 구간을 $1\,\mathrm{nm}$ 간격으로 훑을 때의 밸리 준위 간격 $E_{\mathrm{VS}}(X)$ 수치 모의 비교($\sigma_\Delta = 35\,\mu\mathrm{eV}$). (a) 매 위치마다 독립적인 난수를 뽑으면 $1\,\mathrm{nm}$마다 값이 비물리적으로 뾰족하게 튄다. (b) 공간 상관 척도 $a_x = 15\,\mathrm{nm}$의 공간 공분산을 반영하면 실제 실험처럼 수십 nm 스케일의 부드러운 언덕과 계곡이 형성되며, 우연히 $\Delta_R \approx 0$과 $\Delta_I \approx 0$이 동시에 만족되는 지점에서 낮은 $E_{\mathrm{VS}}$ 포켓($9.5\,\mu\mathrm{eV}$)이 나타난다.](figures/white-noise-vs-correlated.png){#fig-white-noise-vs-correlated}

**예제 8.3 (거리별 상관계수 수치 계산).** 수평 포락선 상관 길이가 $a_x = a_y = 15\,\mathrm{nm}$이고 총 분산 매개변수가 $\sigma_\Delta = 40\,\mu\mathrm{eV}$인 양자점을 $x$축을 따라 이동시킬 때, 공분산과 상관계수 $\rho(\delta x) = \exp(-\delta x^2 / 2a_x^2)$의 변화를 계산해 보자.

- 같은 위치($\delta x = 0$)에서 실수부 분산은 $\sigma_\Delta^2/2 = 40^2 / 2 = 800\,(\mu\mathrm{eV})^2$이다.
- 각 이동 거리에서의 상관계수는 다음과 같다.

| 이동 거리 $\delta x$ | $\delta x / a_x$ | 상관계수 $\rho(\delta x)$ | 공분산 ($(\mu\mathrm{eV})^2$) | 물리적 해석 |
|---:|---:|---:|---:|----------|
| $1\,\mathrm{nm}$ | $0.07$ | $0.998$ ($99.8\%$) | $798$ | 인접 위치의 결합값이 비슷함 |
| $5\,\mathrm{nm}$ | $0.33$ | $0.946$ ($94.6\%$) | $757$ | 여전히 90% 이상 강한 상관 유지 |
| $15\,\mathrm{nm}$ | $1.00$ | $0.607$ ($60.7\%$) | $485$ | 한 상관 척도만큼 이동 |
| $30\,\mathrm{nm}$ | $2.00$ | $0.135$ ($13.5\%$) | $108$ | 상관이 약해짐 |
| $45\,\mathrm{nm}$ | $3.00$ | $0.011$ ($1.1\%$) | $8.9$ | 작은 상관이 남음 |

## 8.3 실공간 이동과 복소평면 궤적의 매칭 {#sec-complex-trajectory}

문헌에서 **"셔틀링 궤적이 원점을 에워싸거나 급격히 방향을 바꾼다"**고 말할 때, 그 궤적은 전자가 움직이는 **실공간(real space) 경로가 아니라 복소평면(complex plane) 위에 찍히는 $\Delta_{\mathrm{int}}(X)$ 값의 궤적**이다.

- **실공간 (소자 내부):** 양자점 속 전자는 컨베이어 게이트를 따라 그냥 $X$축 일직선으로 반듯하게 직진한다(예: $X = 0 \to 10 \to 15 \to 20\,\mathrm{nm}$).
- **복소평면 (수학적 그래프):** 가로축이 실수부 $\Delta_R$, 세로축이 허수부 $\Delta_I$인 에너지 평면(단위: $\mu\mathrm{eV}$)이다. 전자가 실공간 위치 $X$에 도달할 때마다 그 위치의 결합값 $(\Delta_R(X), \Delta_I(X))$를 이 평면 위에 점으로 찍고 순서대로 이으면 연속적인 곡선이 된다.

$$
E_{\mathrm{VS}}(X) = 2\sqrt{\Delta_R(X)^2 + \Delta_I(X)^2},
\qquad
\phi_v(X) = \arg\bigl(\Delta_R(X) + i\Delta_I(X)\bigr).
$$

- **복소평면의 원점 $(0, 0)$은 무엇인가?** 실공간의 출발점 $X = 0$이 아니다. 실공간을 직진하다가 우연히 그 위치에서 $\Delta_R(X) = 0$과 $\Delta_I(X) = 0$이 **동시에** 성립하여 $E_{\mathrm{VS}}(X) = 0$이 되는 특별한 조건이다.
- **원점까지의 거리:** $|\Delta_{\mathrm{int}}(X)| = E_{\mathrm{VS}}(X)/2$. 원점에서 멀면 $E_{\mathrm{VS}}$가 크고, 원점 코앞으로 다가갈수록 $E_{\mathrm{VS}}$가 작아진다.
- **원점 기준 각도**는 $\phi_v(X)$다. 예를 들어 원점 가까이에서 옆으로 비껴 지나가면, 원점에서 점을 잇는 선이 짧은 이동에도 큰 각도로 돌아간다. 반대로 원점을 향한 직선 위에서 접근했다가 되돌아오면 각도는 그대로다. 그림 8.3과 8.4가 두 경우를 보여 준다.

![**그림 8.3.** 실공간 직선 이동과 복소평면 궤적의 1:1 매칭. (a) 전자는 실공간에서 $X = 0 \to 10 \to 15 \to 20\,\mathrm{nm}$로 반듯하게 직진한다. (b) 같은 구간의 복소 결합 $(\Delta_R, \Delta_I)$를 복소평면에 찍으면, $X=0\,\mathrm{nm}$의 결합 $(50,0)\,\mu\mathrm{eV}$는 (b)의 확대 범위 오른쪽 밖에 있고, $10\text{--}20\,\mathrm{nm}$ 구간에서는 원점 $(0,0)$ 바로 위 높이 $5\,\mu\mathrm{eV}$를 스쳐 지나며 각도 $\phi_v$가 $45^\circ \to 90^\circ \to 135^\circ$로 단 $10\,\mathrm{nm}$ 만에 $90^\circ$나 회전한다.](figures/realspace-to-complex-map.png){#fig-realspace-to-complex-map}

**예제 8.4 (구체적 숫자로 읽는 실공간–복소평면 대응).** 그림 8.3의 예시에서 전자가 실공간 $X = 0 \to 10 \to 15 \to 20\,\mathrm{nm}$로 직진할 때의 결합값, 준위 간격, 위상을 표로 정리하면 다음과 같다($10\text{--}20\,\mathrm{nm}$ 구간은 직선 보간).

| 실공간 위치 $X$ (nm) | 복소 결합 $\Delta_{\mathrm{int}}$ ($\mu\mathrm{eV}$) | 원점 거리 $\lvert\Delta_{\mathrm{int}}\rvert$ ($\mu\mathrm{eV}$) | 준위 간격 $E_{\mathrm{VS}}$ ($\mu\mathrm{eV}$) | 결합 위상 $\phi_v$ |
|---:|---:|---:|---:|---:|
| $0$ | $50 + 0i$ | $50.00$ | $100.0$ | $0^\circ$ |
| $10$ | $+5 + 5i$ | $7.07$ | $14.14$ | $45^\circ$ |
| $15$ | $0 + 5i$ | $5.00$ | $10.00$ | $90^\circ$ |
| $20$ | $-5 + 5i$ | $7.07$ | $14.14$ | $135^\circ$ |

$X = 10\,\mathrm{nm}$에서 $20\,\mathrm{nm}$로 불과 $10\,\mathrm{nm}$ 직진하는 동안 복소평면의 점은 $(5, 5)$에서 $(-5, 5)$로 원점 바로 위를 지나며 각도 $\phi_v$가 $90^\circ$ 회전한다. 반면 만약 궤적이 원점을 향해 일직선으로 다가갔다가 그대로 되돌아 나오면 어떻게 될까? 그림 8.4가 바로 그 대비를 보여 준다.

![**그림 8.4.** 경로 전체에서 정확히 같은 $E_{\mathrm{VS}}(X)$를 주는 두 교육용 모형. (a) 갈색 경로(`Varying phase`)는 $A(4+i) \to M(i) \to B(-4+i)\,\mu\mathrm{eV}$로 원점 위를 스쳐 지나고, 청록색 경로(`Fixed phase`)는 같은 원점 거리만 취해 양의 실수축 위를 $4.12 \to 1 \to 4.12\,\mu\mathrm{eV}$로 왕복한다. (b) 두 모형의 $E_{\mathrm{VS}}(X)$ 곡선은 완벽히 겹친다. (c) 그러나 위상 $\phi_v$는 갈색 모형에서 $14^\circ \to 90^\circ \to 166^\circ$로 $152^\circ$나 변하는 반면, 청록색 모형에서는 내내 $0^\circ$로 고정된다.](figures/gap-phase.png){#fig-gap-phase}

**복소평면 궤적이 원점에 가까워져 $E_{\mathrm{VS}}$가 작아진다는 사실 하나만으로 위상이 변하거나 전이(valley leakage)가 반드시 일어나는 것은 아니다.** 청록색 경로처럼 원점까지 거리가 $1\,\mu\mathrm{eV}$($E_{\mathrm{VS}} = 2\,\mu\mathrm{eV}$)까지 줄어들더라도 각도 $\phi_v$가 전혀 변하지 않는 경로와, 갈색 경로처럼 같은 $E_{\mathrm{VS}}$를 겪으면서 위상이 $152^\circ$나 돌아가는 경로는 동역학이 완전히 다르다(이 차이는 9장에서 정량적으로 계산한다). 청록색 경로의 해밀토니안은 모든 위치에서 같은 파울리 행렬에 양의 계수를 곱한 형태다. 따라서 고립된 2준위 모형에서 바닥 상태로 출발하면, 크기가 시간에 따라 변해도 상태에는 위상만 더해진다.

### 무질서 지배 영역에서 저간격 포켓(low-gap pocket)은 얼마나 자주 나타나는가?

8.2절의 무질서 지배 영역 모형($\Delta_0 \approx 0$)에서는 $\Delta_R$과 $\Delta_I$가 각각 평균 0, 분산 $\sigma_\Delta^2/2$인 독립 가우스 변수다. 평균이 0이고 분산이 같은 독립 가우스 변수 둘의 제곱합의 제곱근은 **레일리 분포(Rayleigh distribution)**를 따르므로, 임의의 한 위치에서 $E_{\mathrm{VS}} = 2\sqrt{\Delta_R^2 + \Delta_I^2}$의 평균값과 특정 기준 $E_c$ 아래로 떨어질 확률은 닫힌 식으로 바로 계산된다. [1]

$$
\bar{E}_{\mathrm{VS}} = \sqrt{\pi}\,\sigma_\Delta \simeq 1.77\,\sigma_\Delta,
\qquad
P(E_{\mathrm{VS}} < E_c) = 1 - \exp\!\left(-\frac{E_c^2}{4\sigma_\Delta^2}\right).
$$

예를 들어 $\sigma_\Delta=30\,\mu\mathrm{eV}$이면 평균 간격은 $53.2\,\mu\mathrm{eV}$다. 한 지점에서 간격이 $10\,\mu\mathrm{eV}$ 미만일 확률은 $2.74\%$, $20\,\mu\mathrm{eV}$ 미만일 확률은 $10.5\%$다. 평균만 보면 이런 작은 간격을 놓치기 쉽다.

한편 긴 경로에서 작은 간격을 한 번이라도 만날 확률은 각 지점의 값이 얼마나 상관되어 있는지에 달려 있다. 비교를 위해 서로 독립인 지점 20개를 가정하면 $10\,\mu\mathrm{eV}$ 미만인 곳을 한 번 이상 만날 확률은 $1-(1-0.0274)^{20}\simeq42.6\%$다. 실제 셔틀링 경로는 가까운 위치가 상관되어 있으므로, 실제 경로의 확률은 그 경로의 길이와 공간 상관을 반영해 따로 계산한다. 평균 결합 $\Delta_0$를 무시할 수 없는 경우에는 동일한 가우스 성분 가정 아래 크기가 레일리 분포에서 라이스 분포(Rice distribution)로 바뀐다. [4]

## 8.4 모형 지도와 실제 실험에서 확인한 것 {#sec-disorder-experiments}

**사례 1 — 복소평면 궤적과 밸리 여기의 연결 (Losert et al., *PRX Quantum* 2024, Fig. 2).**
Losert 등은 8.2절의 합금 무질서 모형으로 2차원 공간의 $\operatorname{Re}\Delta$, $\operatorname{Im}\Delta$, $E_{\mathrm{VS}}$ 지도를 생성하고, 그 위를 직선으로 이동하는 양자점의 복소평면 궤적과 밸리 누설 확률(valley leakage)을 한 그림(Fig. 2(a)–(f))에 대응시켰다. 실공간에서는 반듯하게 직진하더라도 무질서 때문에 복소평면에서는 구불구불한 궤적이 그려지며, 이 궤적이 원점 근처를 스쳐 지나며 각도 $\phi_v$가 빠르게 변하는 구간에서 모의 계산의 밸리 여기 확률이 커졌다. [1]

**사례 2 — 실제 컨베이어 소자의 부드러운 $E_{\mathrm{VS}}$ 지형 (Volmer et al., *Nature Communications* 2026).**
Volmer 등은 $40\,\mathrm{nm}\times 400\,\mathrm{nm}$ 영역에서 위치별 $E_{\mathrm{VS}}$ 지도를 얻었다. 경로를 따라 높은 간격과 낮은 간격이 구간별로 이어졌으며, 논문이 보고한 간격 범위는 약 $1.5\text{--}200\,\mu\mathrm{eV}$다. 작은 간격은 $|\Delta_{\mathrm{int}}|$가 작다는 뜻이다. 두 성분이 각각 어떻게 변하는지, 성분별 공분산이 8.2절의 식을 따르는지 확인하려면 준위 간격 외의 정보도 필요하다. [2]

예를 들어 Volmer 등의 2024년 논문에서는 측정한 준위 간격의 공간 상관 척도가 그 소자의 양자점 크기와 비슷하다고 보고했다. 2026년 논문의 토의에서는 복소 결합 추정에 $g$-인자 지도를 활용할 수 있다고 언급하며, 상세 분석은 별도 프리프린트(arXiv:2603.01844)를 원문의 참고문헌 59로 가리킨다. 준위 간격 지도의 공간 상관은 측정된 간격에서 계산한 값이고, 위상은 추가 신호를 모형과 결합해 추정하는 값이다. [2, 5]

## 8.5 스핀과 밸리의 양자화 축 — 블로흐 구 대응 {#sec-bloch-axis}

이제 7장과 8장의 내용을 하나의 기하학적 그림으로 묶어 9장의 동역학으로 건너갈 다리를 놓자. 7.3절의 밸리 해밀토니안 $H_v = \Delta_R \tau_x - \Delta_I \tau_y$를 스핀 제만 해밀토니안과 나란히 적어 보자.

$$
H_s = \frac{g\mu_B}{2}\,\mathbf B \cdot \boldsymbol\sigma,
\qquad
H_v(X) = \mathbf h_v(X) \cdot \boldsymbol\tau,
\qquad
\mathbf h_v(X) = \bigl(\Delta_R(X),\; -\Delta_I(X),\; 0\bigr).
$$

두 식 모두 파울리 행렬의 계수 세 개를 벡터로 묶어 쓴 2준위 해밀토니안이다.

![**그림 8.5.** 스핀과 밸리 블로흐 구의 양자화 축 비교. (a) $+x$ 방향 실제 자기장 $\mathbf B$ 속의 전자 스핀($g>0$, $xz$ 단면). 들뜬 상태 $|e\rangle$는 $\mathbf B$와 같은 $+x$, 바닥 상태 $|g\rangle$는 반대인 $-x$를 가리킨다. (b) $\Delta = 5i\,\mu\mathrm{eV}$($\phi_v = 90^\circ$)인 밸리의 적도면($xy$ 평면) 위에서 본 모습. $\mathbf h_v = (0, -5, 0)$이 $-y$를 가리키므로 바닥 상태 $|g\rangle$는 정반대인 $+y$를 가리킨다. (c) 예제 8.4의 직선 셔틀링($X = 10 \to 15 \to 20\,\mathrm{nm}$) 동안 $\phi_v$가 $45^\circ \to 90^\circ \to 135^\circ$로 변하면, 바닥 상태 $|g(X)\rangle$의 방향도 적도면 위에서 $135^\circ \to 90^\circ \to 45^\circ$로 $90^\circ$ 회전한다.](figures/spin-valley-axes.png){#fig-spin-valley-axes}

- **$\mathbf h_v$는 실제 자기장인가?** 여기서 $\mathbf h_v$는 양자우물 계면의 전기적 퍼텐셜 $U_{\mathrm{qw}}$가 만든 복소 결합 $\Delta_{\mathrm{int}}$를 파울리 행렬로 묶어 적은 **에너지 단위($\mu\mathrm{eV}$)의 수학적 유효 장(pseudo-magnetic field)**이다.
- **양자화 축(quantization axis)의 역할:** 실제 스핀에서 자기장 $\mathbf B$의 방향이 스핀 고유상태의 기준 축을 정하듯, 밸리 블로흐 구(북극은 $|+z\rangle$, 남극은 $|-z\rangle$)에서는 이 유효 장 벡터 $\mathbf h_v(X)$의 방향이 바로 그 위치 $X$에서의 **순간 밸리 고유기저 $\{|e(X)\rangle, |g(X)\rangle\}$의 양자화 축**이 된다.
- **적도면 위의 각도 부호:** $\mathbf h_v$의 $z$성분이 0이므로 $\mathbf h_v(X)$는 항상 밸리 블로흐 구의 **적도면($xy$ 평면)** 위에 놓인다. 또한 $y$ 성분이 $-\Delta_I$이므로, 복소평면에서 결합 $\Delta_{\mathrm{int}}$의 각도가 $+\phi_v$일 때 블로흐 구 적도면에서 $\mathbf h_v$가 가리키는 방위각은 **$-\phi_v$**다.
- **왜 스핀과 밸리 모두 바닥 상태 $|g\rangle$가 장의 반대 방향인가?** $g>0$인 전자의 자기모멘트 $\boldsymbol\mu=-g\mu_B\boldsymbol\sigma/2$는 스핀과 반대 방향이다. 제만 해밀토니안 $H_s=-\boldsymbol\mu\cdot\mathbf B=\frac{g\mu_B}{2}\mathbf B\cdot\boldsymbol\sigma$에서 바닥 상태의 블로흐 벡터는 $\mathbf B$와 반대 방향을 가리킨다. 밸리에서는 $H_v=\mathbf h_v\cdot\boldsymbol\tau$로 정했으므로 고유값은 $\mathbf h_v$와 같은 방향 상태가 $+|\mathbf h_v| = +|\Delta_{\mathrm{int}}|$(들뜬 상태 $|e\rangle$), **반대 방향 상태가 $-|\mathbf h_v| = -|\Delta_{\mathrm{int}}|$(바닥 상태 $|g\rangle$)**다.
- **밸리 '방향'의 물리적 뜻:** 밸리 블로흐 구 위에서 화살표가 적도면을 따라 돌아간다는 것은 전자가 실제 3차원 공간에서 팽이처럼 회전한다는 뜻이 아니라, 두 결정 운동량 상태 $|+z\rangle$와 $|-z\rangle$가 중첩될 때 두 성분의 **상대위상**이 바뀐다는 뜻이다. 7.5절의 규약에서는 바닥 상태의 상대위상이 $\pi-\phi_v(X)$다.

양자점이 합금 무질서 위를 움직이면 위치 $X$에 따라 유효 장 $\mathbf h_v(X)$의 길이($|\Delta_{\mathrm{int}}|$)와 방향($-\phi_v$)이 계속 바뀐다. 복소평면 궤적이 그림 8.4의 갈색 경로처럼 원점을 비껴 가면, 순간 바닥 상태 $|g(X)\rangle$의 방향도 빠르게 돌아갈 수 있다. **그렇다면 처음에 바닥 상태에 놓여 있던 실제 전자 상태 $|\psi(t)\rangle$는 언제 이 회전하는 바닥 상태 $|g(X(t))\rangle$를 무사히 따라가고, 언제 따라가지 못해 들뜬 상태 $|e(X(t))\rangle$로 튕겨 나갈까?** 9장에서는 시간 의존 슈뢰딩거 방정식과 회전 좌표계 변환을 통해 이 질문에 정량적으로 답한다.

## 이해 확인 (개념 점검)

1. 셔틀링 시뮬레이션에서 위치별 $\Delta_{\mathrm{int}}(X)$를 생성할 때, 왜 $1\,\mathrm{nm}$ 간격의 매 격자점마다 독립적인 난수를 뽑으면 안 되는가?
2. 실공간에서는 양자점이 일직선으로 이동하는데도 복소평면 $(\Delta_R, \Delta_I)$ 궤적이 원점 근처를 스쳐 지나갈 때, $E_{\mathrm{VS}}$와 결합 위상 $\phi_v$에는 각각 어떤 일이 일어나는가?
3. 실제 Si/SiGe 컨베이어 소자(Volmer et al., 2026)의 $E_{\mathrm{VS}}$ 지도에서 가까운 위치들의 준위 간격은 어떻게 이어지는가? 이 지도만으로 복소 결합의 성분별 공분산까지 구할 수 있는가?
4. 밸리 블로흐 구의 유효 장 $\mathbf h_v$는 실제 자기장인가? 또 스핀과 밸리 모두 바닥 상태 $|g\rangle$가 장($\mathbf B$, $\mathbf h_v$)의 반대 방향을 가리키는 이유는 각각 무엇인가?

**1번 해설.** 양자점의 전자 포락선 파동함수가 지름 수십 nm에 이르는 유한한 공간 크기를 가지므로, 인접한 두 위치의 양자점은 상당 부분 같은 원자들의 합금 무질서를 공유한다. 따라서 $\Delta_R$과 $\Delta_I$는 위치 사이에 공간 공분산(spatial covariance)을 가지며, 포락선 폭 스케일로 부드럽게 변해야 한다.

**2번 해설.** $E_{\mathrm{VS}}=2|\Delta|$이므로 원점에 가까워지면 준위 간격이 작아진다. 원점 옆을 가로질러 비껴 가면 $\phi_v$가 짧은 거리에서 빠르게 변할 수 있다. 원점을 향하는 방향으로만 접근하면 각도는 그대로다. 그림 8.4의 두 경로를 비교해 보자.

**3번 해설.** 가까운 위치의 측정 간격이 구간별로 이어지는 모습을 관찰할 수 있다. 이는 공간 상관을 넣은 모형과 정성적으로 맞는다. 다만 $E_{\mathrm{VS}}/2$는 복소평면에서 원점까지의 거리이므로 실수부와 허수부 각각의 공분산을 추정하려면 위상에 관한 정보나 추가 모형이 필요하다.

**4번 해설.** $\mathbf h_v$는 실제 자기장이 아니라 계면의 전기적 퍼텐셜이 만든 복소 결합을 파울리 행렬 계수로 묶은 에너지 단위의 유효 장이다. 바닥 상태의 블로흐 벡터가 장과 반대 방향인 이유는, 전자 스핀($g>0$)에서는 음전하($-e$) 때문에 $H_s = -\boldsymbol\mu\cdot\mathbf B = +\frac{g\mu_B}{2}\mathbf B\cdot\boldsymbol\sigma$의 $+$ 부호가 생겨서이고, 밸리에서는 전하 부호가 아니라 해밀토니안을 $H_v = +\mathbf h_v \cdot \boldsymbol\tau$로 정의했기 때문이다.

## 계산 연습 문제

**문제 1 (구속 세기와 상자 안 격자 자리 수).** Si/SiGe 양자점의 수평 궤도 구속 에너지가 (a) $\hbar\omega = 1.0\,\mathrm{meV}$일 때와 (b) $\hbar\omega = 4.0\,\mathrm{meV}$일 때의 조화진동자 길이 $\ell_0 = \sqrt{\hbar / (m_t^*\omega)}$ ($m_t^* = 0.19\,m_0$)를 각각 구하라. 포락선이 가로·세로 $2\ell_0$, 높이 $8\,\mathrm{nm}$ 상자에 퍼져 있다고 어림할 때(원자 밀도 $50\,\mathrm{nm}^{-3}$), 각 경우에 이 상자 안의 격자 자리 수는 대략 몇 개인가?

**문제 2 (결정론적 결합과 무질서 보정의 복소 합).** 평균 결합이 $\Delta_0 = 20\,\mu\mathrm{eV}$인 소자에서 합금 무질서 보정 $\delta\Delta$의 크기가 $15\,\mu\mathrm{eV}$이다. $\delta\Delta$의 위상각이 (a) $0^\circ$, (b) $90^\circ$, (c) $180^\circ$일 때 각각의 준위 간격 $E_{\mathrm{VS}}$와 전체 결합 위상 $\phi_v$를 구하라.

**문제 3 (2차원 공간 공분산과 10% 상관 거리).** 8.2절의 가우스 공분산 모형에서 $a_x = a_y = 15\,\mathrm{nm}$라고 하자.

(a) 양자점을 $x$ 방향으로 $a_x$, $y$ 방향으로 $a_y$만큼 동시에 옮겼을 때($\delta x = a_x, \delta y = a_y$) 공분산은 같은 위치 분산의 몇 배인가?

(b) $x$ 방향으로만 이동할 때 상관계수가 $10\%$($0.10$)로 떨어지는 거리 $\delta x$는 몇 nm인가?

**문제 4 (무질서 지배 영역의 저간격 포켓 확률).** $\Delta_0 = 0$인 무질서 지배 영역에서 $\sigma_\Delta = 30\,\mu\mathrm{eV}$이다.

(a) 임의의 한 위치에서 평균 밸리 준위 간격 $\bar{E}_{\mathrm{VS}}$를 구하라.

(b) 임의의 한 위치에서 $E_{\mathrm{VS}} < 10\,\mu\mathrm{eV}$가 될 확률과 $E_{\mathrm{VS}} < 20\,\mu\mathrm{eV}$가 될 확률을 각각 계산하라.

**문제 5 (원점 근접 직선 경로의 간격·위상·블로흐 축 추적).** 양자점이 무차원 위치 변수 $u \in [0, 10]$을 따라 움직일 때 복소 결합이 $\Delta_{\mathrm{int}}(u) = [(5-u)+2i]\,\mu\mathrm{eV}$로 변한다고 하자.

(a) $E_{\mathrm{VS}}$가 최소가 되는 위치 $u_*$와 그때의 최소 준위 간격은 얼마인가?

(b) $u = 0, 5, 10$에서 각각의 $E_{\mathrm{VS}}$, 결합 위상 $\phi_v$, 그리고 전체 구간의 총 위상 회전량 $\Delta\phi_v = \phi_v(10) - \phi_v(0)$을 구하라.

(c) $u = 0, 5, 10$에서 밸리 블로흐 구 적도면 위 유효 장 $\mathbf h_v$의 방위각($-\phi_v$)과 바닥 상태 $|g\rangle$의 방위각을 각각 적으라.

**문제 6 (복소 결합에서 블로흐 벡터와 고유상태까지 한 번에 구하기).** 어떤 위치에서 $\Delta_{\mathrm{int}} = (-3 + 4i)\,\mu\mathrm{eV}$이다.

(a) 유효 장 벡터 $\mathbf h_v = (\Delta_R, -\Delta_I, 0)$와 크기 $|\mathbf h_v|$, 그리고 밸리 준위 간격 $E_{\mathrm{VS}}$를 구하라.

(b) 복소평면 각도 $\phi_v$와 블로흐 구 위 $\mathbf h_v$의 방위각을 각각 구하라.

(c) 고정 bare-valley 기저로 바닥 상태 $|g\rangle$와 들뜬 상태 $|e\rangle$를 명시적으로 적으라.

### 계산 연습 문제 풀이

~~~{=latex}
\begingroup
\setlength{\parskip}{3pt plus 1pt}
\setlength{\abovedisplayskip}{5pt plus 1pt}
\setlength{\belowdisplayskip}{5pt plus 1pt}
~~~

~~~{=latex}
\begin{samepage}
~~~

**문제 1 풀이.** 예제 8.2의 $\hbar\omega = 2.0\,\mathrm{meV} \implies \ell_0 \simeq 14.16\,\mathrm{nm}$에서 $\ell_0 \propto 1/\sqrt{\hbar\omega}$ 관계를 이용할 수 있다.

- **(a)** $\hbar\omega = 1.0\,\mathrm{meV}$: $\ell_0 \simeq 20.0\,\mathrm{nm}$, 대표 폭 $2\ell_0 \simeq 40.0\,\mathrm{nm}$. 격자 자리 수 $\simeq 40 \times 40 \times 8 \times 50 = 6.4 \times 10^5$개.
- **(b)** $\hbar\omega = 4.0\,\mathrm{meV}$: $\ell_0 \simeq 10.0\,\mathrm{nm}$, 대표 폭 $2\ell_0 \simeq 20.0\,\mathrm{nm}$. 격자 자리 수 $\simeq 20 \times 20 \times 8 \times 50 = 1.6 \times 10^5$개.

궤도 간격을 네 배로 높이면 대표 폭은 절반, 수평 면적과 상자 안의 격자 자리 수는 각각 4분의 1이 된다.

~~~{=latex}
\end{samepage}
~~~

~~~{=latex}
\begin{samepage}
~~~

**문제 2 풀이.**

- **(a)** $0^\circ$ ($\delta\Delta = +15\,\mu\mathrm{eV}$): $\Delta_{\mathrm{int}} = 35\,\mu\mathrm{eV} \implies E_{\mathrm{VS}} = 70\,\mu\mathrm{eV}$, $\phi_v = 0^\circ$.
- **(b)** $90^\circ$ ($\delta\Delta = +15i\,\mu\mathrm{eV}$): $\Delta_{\mathrm{int}} = (20 + 15i)\,\mu\mathrm{eV} \implies |\Delta_{\mathrm{int}}| = \sqrt{400 + 225}\,\mu\mathrm{eV} = 25\,\mu\mathrm{eV}$, $E_{\mathrm{VS}} = 50\,\mu\mathrm{eV}$, $\phi_v = \arctan(15/20) \simeq 36.9^\circ$.
- **(c)** $180^\circ$ ($\delta\Delta = -15\,\mu\mathrm{eV}$): $\Delta_{\mathrm{int}} = 5\,\mu\mathrm{eV} \implies E_{\mathrm{VS}} = 10\,\mu\mathrm{eV}$, $\phi_v = 0^\circ$.

~~~{=latex}
\end{samepage}
~~~

**문제 3 풀이.**
(a) $\exp\!\left(-\frac{a_x^2}{2a_x^2} - \frac{a_y^2}{2a_y^2}\right) = \exp(-1/2 - 1/2) = e^{-1} \simeq 0.368$배(약 $36.8\%$).

(b) $\exp(-\delta x^2/2a_x^2)=0.10$의 양변에 자연로그를 취하면 $\delta x^2/(2a_x^2)=\ln 10$이다. 따라서 $\delta x=a_x\sqrt{2\ln 10}\simeq 32.2\,\mathrm{nm}$다.

**문제 4 풀이.**
(a) $\bar{E}_{\mathrm{VS}} = \sqrt{\pi}\,\sigma_\Delta \simeq 1.7725 \times 30 \simeq 53.2\,\mu\mathrm{eV}$.

(b) $P(E_{\mathrm{VS}} < 10) = 1 - \exp\!\left(-\frac{10^2}{4\times 30^2}\right) = 1 - e^{-1/36} \simeq 0.0274$ ($2.74\%$).
$P(E_{\mathrm{VS}} < 20) = 1 - \exp\!\left(-\frac{20^2}{4\times 30^2}\right) = 1 - e^{-1/9} \simeq 0.1052$ ($10.5\%$).

**문제 5 풀이.**
(a) $|\Delta_{\mathrm{int}}(u)| = \sqrt{(5-u)^2 + 4}$이므로 $u_* = 5$에서 최솟값 $2\,\mu\mathrm{eV}$를 갖고, 최소 준위 간격은 $E_{\mathrm{VS,min}} = 4.0\,\mu\mathrm{eV}$다.

(b) 각 위치의 값은 다음과 같다.

- $u = 0$: $\Delta = (5 + 2i)\,\mu\mathrm{eV}$, $E_{\mathrm{VS}} = 2\sqrt{29}\,\mu\mathrm{eV} \simeq 10.77\,\mu\mathrm{eV}$, $\phi_v = \arctan(2/5) \simeq 21.8^\circ$.
- $u = 5$: $\Delta = 2i\,\mu\mathrm{eV}$, $E_{\mathrm{VS}} = 4.00\,\mu\mathrm{eV}$, $\phi_v = 90.0^\circ$.
- $u = 10$: $\Delta = (-5 + 2i)\,\mu\mathrm{eV}$, $E_{\mathrm{VS}} = 10.77\,\mu\mathrm{eV}$, $\phi_v = 180^\circ - 21.8^\circ = 158.2^\circ$.

총 위상 회전량은 $\Delta\phi_v = 158.2^\circ - 21.8^\circ = 136.4^\circ$다.

(c) $\mathbf h_v$의 방위각($-\phi_v$)은 $-21.8^\circ \to -90.0^\circ \to -158.2^\circ$로 변한다. 바닥 상태 $|g\rangle$는 정반대($-\phi_v + 180^\circ$)를 가리키므로 $+158.2^\circ \to +90.0^\circ \to +21.8^\circ$로 적도면 위에서 $136.4^\circ$ 시계 방향 회전한다.

~~~{=latex}
\begin{samepage}
~~~

**문제 6 풀이.**
(a) $\Delta_R = -3$, $\Delta_I = +4$이므로 $\mathbf h_v = (-3, -4, 0)\,\mu\mathrm{eV}$다. 크기는 $|\mathbf h_v| = \sqrt{9 + 16} = 5\,\mu\mathrm{eV}$이고 $E_{\mathrm{VS}} = 10\,\mu\mathrm{eV}$다.

(b) $\Delta_{\mathrm{int}} = -3 + 4i$는 제2사분면에 있으므로 $\phi_v = 180^\circ - \arctan(4/3) \simeq 126.9^\circ$다. 블로흐 구 위 $\mathbf h_v = (-3, -4, 0)$은 제3사분면에 놓이며 방위각은 $-\phi_v \simeq -126.9^\circ$ (또는 $+233.1^\circ$)다.

(c) $e^{-i\phi_v} = \frac{\Delta_{\mathrm{int}}^*}{|\Delta_{\mathrm{int}}|} = \frac{-3 - 4i}{5}$이므로:
$$
|g\rangle = \frac{1}{\sqrt{2}}\!\left(|+z\rangle + \frac{3+4i}{5}|-z\rangle\right),
\qquad
|e\rangle = \frac{1}{\sqrt{2}}\!\left(|+z\rangle - \frac{3+4i}{5}|-z\rangle\right).
$$

~~~{=latex}
\end{samepage}
~~~

~~~{=latex}
\endgroup
~~~

### 참고문헌

1. M. P. Losert et al., *PRX Quantum* **5**, 040322 (2024). §III.B, 식 (6), 그림 2. [DOI](https://doi.org/10.1103/PRXQuantum.5.040322)
2. M. Volmer et al., *Nature Communications* **17**, 5448 (2026). 위치별 밸리 준위 간격 지도와 셔틀링 중 스핀 결맞음. [DOI](https://doi.org/10.1038/s41467-026-74382-5)
3. National Physical Laboratory, *NPL Report CMAM 11*, §3.3. [Si 격자 상수와 단위셀의 원자 수](https://eprintspublications.npl.co.uk/815/1/cmam11.pdf).
4. M. P. Losert et al., *Physical Review B* **108**, 125405 (2023). 합금 무질서와 밸리 준위 간격의 라이스 분포. [DOI](https://doi.org/10.1103/PhysRevB.108.125405)
5. M. Volmer et al., *npj Quantum Information* **10**, 61 (2024). 측정한 밸리 준위 간격의 공간 상관. [DOI](https://doi.org/10.1038/s41534-024-00852-7)
