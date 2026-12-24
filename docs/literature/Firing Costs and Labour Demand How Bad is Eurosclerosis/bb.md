# Firing Costs and Labour Demand: How Bad is Eurosclerosis?

SAMUEL BENTOLILA
Bank of Spain

and

GIUSEPPE BERTOLA
Princeton University

This paper proposes a model of firms' optimal employment policies under linear adjustment costs. We find that firing costs have a larger effect on firms' propensity to fire than to hire, and (slightly) increase average long-run employment. Calibrating the model with realistic parameter values, we argue that high firing costs, slower and more uncertain growth, and lower attrition rates after the first oil shock can explain some features of employment's dynamic behaviour in the largest European countries.

## 1. INTRODUCTION

It is frequently argued that the strict regulation of European labour markets can have a role in explaining the poor employment performance of European countries in the nineteen-seventies and eighties. Generous unemployment benefits, restrictions on hiring and firing, and restrained wage competition are thought to have led to rigid, "Eurosclerotic"—as dubbed by Giersch (1985)—economies, which could not cope with the big shocks of the 1970's. In particular, Blanchard et al. (1986) argue that firms could costlessly consent to tenure and severance pay arrangements in the 1960's: strong and stable growth of desired employment assured that excess hiring was a mistake of at most a few months. Conversely, in the 1970's and 1980's demand growth has been low and volatile, workers have been wary of quitting because of the slim chances of finding another job, and fear of high firing costs in downturns has induced firms to be reluctant to hire.

This paper uses continuous-time stochastic control techniques under piecewise linear adjustment costs to formalize these insights. In the economic literature, similar models have been solved applying financial option pricing results (see e.g. Pindyck (1988), Dixit (1989)). Bertola (1989) shows that solutions obtained by sequential option pricing can also be found by nonstandard control techniques recently developed in the operations research literature, and made accessible to a wider audience by the relatively nontechnical treatment in Harrison (1985).

The model below, following Bertola (1989), extends and adapts Harrison's technical results to deal with realistic functional form assumptions for which a solution is readily available, albeit not in closed form. Numerical solutions confirm and quantify the points made by Blanchard et al., and provide new insights as well: we find that, with realistic parameters, firing costs do not have large effects on hiring decisions, nor do high firing costs reduce the average level of employment, and we rationalize these results by the role of discounting and labour attrition in the firm's dynamic optimization problem.

We proceed to take advantage of our functional form's realism to calibrate the model with estimated parameter values for the four largest European economies, before and after the first oil shock. A partial equilibrium labour demand model cannot, of course, provide a full explanation of the European unemployment experience: we take wage, productivity, and demand behaviour as given, we do not model labour supply, nor do we consider the rationale for the presence of firing costs (which presumably reflect the value attached to employment security). Nevertheless, we argue below that high firing costs can rationalize the dynamic behaviour of European employment in the 1970's and 1980's, and (given slow wage adjustment) can explain the persistence of unemployment in those countries.

The paper is structured as follows. The next section briefly surveys related literature, and introduces and solves our model. The results are discussed at a general level in Section 3; Section 4 proposes an application to the European employment experience; and Section 5 concludes.

## 2. A MODEL OF FIRING AND HIRING COSTS

## A. Survey of the previous literature

The quasi-fixity of labour has been recognized by economists for a long time, at least since the seminal work of Oi (1962). Most formal contributions (and all the empirical ones we know of) have modelled turnover costs in a linear-quadratic framework (see e.g. Holt et al. (1960), Solow (1968) or Sargent (1978)). Our model assumes linear, asymmetric adjustment costs instead. In fact, convexity of adjustment costs is hardly ever justified in the literature. Holt et al. introduced it as a “tolerable approximation over a range” (p. 53), and adopted it for the analytical convenience of certainty equivalence. This simplification, however, leaves out an important aspect: as the model we present below makes clear, the degree of uncertainty about the future is in reality one of the main determinants of a firm’s employment policy. Moreover, with employment protection laws the main source of firing costs in Europe today, a fixed cost per employee appears to be a better approximation to reality (as noted in Nickell (1986)).

Some theoretical work has been devoted to linear labour turnover costs. Kemp and Wan (1974), Nickell (1978, 1986) and Leban and Lesourne (1980) propose continuous-time nonstochastic models. Other authors do consider uncertainty, in discrete time: Gavin (1986) studies a three-period model with serially correlated shocks; Kelsey (1986) and Bentolila (1987) present infinite-horizon models with serially independent shocks. The closest antecedent to our work is Caplin and Krishna (1986): in a discrete-time Markov setting, they prove that the optimal labour demand rule has the discontinuous form we find below and obtain several qualitative results. Working in continuous time, and with a continuous state space, we are better able to characterize quantitatively the labour demand policy of a firm subject to demand uncertainty.

## B. Problem setup

We consider a firm with a linear production technology, that uses only homogeneous labour, L, as a factor of production, and faces a constant elasticity demand function:

$$
Q _ {t} \leq A _ {t} L _ {t}\tag{1}
$$

$$
Q _ {t} = Z _ {t} P _ {t} ^ {1 / (\mu - 1)} \quad 0 <   \mu <   1\tag{2}
$$

where $Q_{t}$ denotes production and sales at time t (inventories are ignored), $P_{t}$ is the product price and $\mu$ is the inverse of the markup factor: the firm's monopoly power decreases when $\mu$ rises. A is labour productivity, and Z indexes the position of the direct demand curve. For simplicity, we assume that productivity grows at a deterministic exponential rate $\vartheta_{a}$ , that the wage rate is constant, and that the only uncertainty arises from movements in demand: $\{Z_{t}\}$ follows the continuous-time equivalent of a logarithmic random walk with drift, a geometric Brownian motion process, with constant mean growth rate $\vartheta_{z}$ and standard deviation $\sigma_{z}$ :

$$
d Z _ {t} = Z _ {t} \vartheta_ {z} d t + Z _ {t} \sigma_ {z} d W _ {t}\tag{3}
$$

where $\{W_{t}\}$ is a standard Wiener process with independent, normally distributed increments. By (3), demand is expected to grow at exponential rate $\vartheta_{z}$ , but the actual rate of growth is random, and the outlook further and further in the future is increasingly uncertain.

The firm pays a wage, w, to its workers and its also bears labour adjustment costs: a hiring cost, H per new employee and a firing cost, F, per dismissed worker. $^{1}$ If the worker leaves voluntarily, the firm bears no firing cost; we assume that the instantaneous exponential attrition rate of labour is constant and denote it by $\delta$ , approximating a real-life situation in which every current employee quits with probability $1 - e^{-\delta}$ in a unit of time.

Since the marginal revenue from a constant elasticity demand function is always positive, equation (1) holds with equality and, combining (1) and (2), revenues are given by $Z_{t}^{1-\mu}(A_{t}L_{t})^{\mu}$ at time t. Note that the solution technique proposed below only requires that reduced-form revenues be written as a constant-elasticity function of employment and exogenous geometric Brownian motion processes. Thus, the assumptions above could be relaxed somewhat, at the cost of notational and analytical complexity, to allow for decreasing returns to scale, stochastic productivity, and stochastic input prices. Further, wages could also be allowed to follow a geometric Brownian motion process with known parameters.

## C. The dynamic optimization problem

The firm chooses an employment policy to maximize its objective function, which we write as the expected present value of cash flows over the infinite future:

$$
V _ {t} \equiv \max _ {\left\{X _ {t} \right\}} E _ {t} \left\{\int_ {t} ^ {\infty} e ^ {- r (\tau - t)} \left[ \left(Z _ {\tau} ^ {1 - \mu} \left(A _ {\tau} L _ {\tau}\right) ^ {\mu} - w L _ {\tau}\right) d \tau - \left(1 _ {[ d X _ {t} > 0 ]} H - 1 _ {[ d X _ {\tau} <   0 ]} F\right) d X _ {\tau} \right] \right\}
$$

subject to the dynamic accumulation constraint

$$
d L _ {t} = d X _ {t} - \delta L _ {t} d t.
$$

Here, r is the required rate of return, $1_{[\cdot]}$ is the indicator function, and $\{X_{t}\}$ is the cumulative labour turnover process ( $dX_{t}>0$ when the firm hires, $dX_{t}<0$ when the firm fires).

The argument of the maximization problem, the $\{X_{t}\}$ stochastic process, must be adapted to the information structure (“filtration”) generated by the $\{Z_{t}\}$ process, $^{2}$ must not cause employment $\{L_{t}\}$ to become negative at any point in time, $^{3}$ and is otherwise unrestricted. In particular, the sample path of $\{X_{t}\}$ can (and does, in the present framework) fail to be differentiable when adjustment costs are not convex and differentiable. The turnover costs component of the value function is therefore defined in terms of Riemann–Stiltjes integrals, with the sample path of $\{X_{t}\}$ as the integrating function, and the discounted piecewise-linear turnover cost function as the integrand; and the labour accumulation constraint similarly allows for non-differentiability of the $\{X_{t}\}$ and $\{L_{t}\}$ sample paths.

## D. Necessary conditions

Defining $\eta_{\tau}\equiv\mu A_{\tau}^{\mu}Z_{\tau}^{1-\mu}L_{\tau}^{\mu-1}$ , the marginal revenue product of labour at time $\tau$ , the following must hold true at all times if the firm is maximizing the expression above:

$$
E _ {t} \left\{\int_ {t} ^ {\infty} (\eta_ {\tau} - w) e ^ {- (r + \delta) (\tau - t)} d \tau \right\} = - F \quad \text { if } d X _ {t} <   0,\tag{4a}
$$

$$
- F <   E _ {t} \left\{\int_ {t} ^ {\infty} (\eta_ {\tau} - w) e ^ {- (r + \delta) (\tau - t)} d \tau \right\} <   H \quad \text { if } d X _ {t} = 0\tag{4b}
$$

$$
E _ {t} \left\{\int_ {t} ^ {\infty} (\eta_ {\tau} - w) e ^ {- (r + \delta) (\tau - t)} d \tau \right\} = H \quad \text { if } d X _ {t} > 0.\tag{4c}
$$

The term in curly brackets in (4a-c) is the path-by-path Hamiltonian shadow value of labour (similar to the deterministic expressions in Nickell (1986)). In the present stochastic framework, the shadow value of labour (or, the partial derivative of the value function with respect to current employment) is the conditional expectation of all such sample-path expressions, taken using the conditional probability distribution generated by $\{Z_{t}\}$ and $\{X_{t}\}$ .

If (4a–c) were not true at a point in time, the firm would not be following the optimal labour demand policy: for example, if it were ever the case that

$$
E _ {t} \left\{\int_ {t} ^ {\infty} (\eta_ {\tau} - w) e ^ {- (r + \delta) (\tau - t)} d \tau \right\} <   - F,
$$

then an optimizing firm should immediately reduce its labour force, as the marginal worker costs more if retained than it costs to fire him/her.

When firing, in (4a), the firm equates the discounted expected marginal revenue product of labour (MRPL) given up by dismissing a worker to the discounted wage cost saved by doing so, minus the dismissal cost paid today. When hiring, in (4c), the firm equates the discounted expected MRPL that the newly hired worker will provide to the discounted wage cost plus the hiring cost today. The currently marginal worker is viewed as marginal throughout the infinite future: since future decisions will be taken optimally, by the envelope theorem they can be taken as given (in probability distribution) when taking the current decision.

The necessary conditions for optimization could be equivalently characterized in terms of a marginal option evaluation problem. In the absence of hiring and firing, a marginal worker could be seen as a dividend-paying asset, with dividend equal to the (positive or negative) excess of her MRPL over the wage she receives, until she quits.

When a worker is hired at the margin, the value of such an asset should equal the out-of-pocket cost H, plus the value of the (forsaken) call option to delay the hiring decision, minus the value of the newly acquired put option to fire him/her; symmetric considerations apply to firing decisions. These requirements are equivalent to those in (4a–c): the equivalence is intuitively appealing, is easy to check in the present framework using standard optimal-stopping techniques, and can be proven for general functional forms adapting the arguments in Bertola (1989) to the case of a positive resale value of capital.

By concavity of the revenue function, (4a-c) is sufficient as well as necessary, provided that the resulting labour demand policy and value functions are well defined. We delay discussion of the employment policy to the next section, where we provide an explicit solution. As to the value function, we can show that it is bounded as long as $r > \vartheta_{z} + \vartheta_{a}\mu/(1-\mu)$ and $H + F \geq 0$ . If $H + F = 0$ , equations (4a-c) collapse to a single condition, valid at all points in time. It is easy to check that $\eta_{\tau} = w + (r + \delta)H = w - (r + \delta)F$ , $\forall \tau$ , satisfies equation (4) in this case.

Setting H = F = 0 to simplify notation, we have an expression for employment, $L_{\tau} = (\mu^{-1} A_{\tau}^{\mu} Z_{\tau}^{1-\mu} / w)^{1/(1-\mu)}$ , at all times $\tau$ ; and cash-flows are given by $Z_{\tau}(A_{\tau}/w)^{\mu/(\mu-1)}[\mu^{1/(1-\mu)}((1/\mu)-1)]$ , $\forall \tau$ . The value function for this case is then easily computed, and is bounded as long as $-r + \vartheta_{z} + \vartheta_{a}\mu/(1-\mu) < 0$ :

$$
\begin{array}{l} V _ {t} = \mu^ {1 / (1 - \mu)} \biggl (\frac {1}{\mu} - 1 \biggr) \int_ {t} ^ {\infty} e ^ {- r (\tau - t)} E _ {t} \{Z _ {\tau} \} (A _ {\tau} / w) ^ {\mu / (\mu - 1)} d \tau \\ \qquad = \mu^ {1 / (1 - \mu)} \biggl (\frac {1}{\mu} - 1 \biggr) Z _ {t} (A _ {t} / w) ^ {\mu / (\mu - 1)} \int_ {t} ^ {\infty} e ^ {- r (\tau - t)} e ^ {\vartheta_ {z} (\tau - t)} e ^ {\vartheta_ {a} (\tau - t) \mu / (\mu - 1)} d \tau \\ \qquad = \mu^ {1 / (1 - \mu)} \biggl (\frac {1}{\mu} - 1 \biggr) Z _ {t} (A _ {t} / w) ^ {\mu / (\mu - 1)} (r - \vartheta_ {z} - \vartheta_ {a} \mu / (1 - \mu)) ^ {- 1}. \end{array}
$$

If turnover is costly, i.e. $H + F > 0$ , the value of the optimization programme must be lower than this, and remains bounded.

## E. Explicit solution

Under the assumptions laid out above, the optimal policy turns out to be a simple one: the firm should allow the marginal revenue product of labour $\{\eta_{t}\}$ to fluctuate between constant lower (d) and upper (u) control barriers. If a demand slump makes the MRPL fall below d, workers are fired so as to raise the MRPL to d; if increased demand, productivity growth, or labour attrition cause the MRPL to rise above u, new employees are hired to bring the MRPL back down to u. The task at hand is to find the optimal resetting points u and d, as a function of the parameters; doing so, we shall be able to show that a well-defined optimal labour demand policy exists for our problem.

When neither hiring nor firing is taking place, the marginal revenue product $\{\eta_{t}\}$ is a constant-elasticity function of geometric processes. By Ito's lemma, in the absence of regulation $\{\eta_{t}\}$ follows a geometric Brownian motion process, with drift $\vartheta_{\eta} \equiv \mu \vartheta_{a} + (1 - \mu)(\vartheta_{z} + \delta - \mu \sigma_{z}^{2}/2)$ and instantaneous standard deviation $\sigma_{\eta} \equiv (1 - \mu)\sigma_{z}$ . The optimal labour demand policy regulates (in the sense of Harrison (1985)) the $\{\eta_{t}\}$ process, never allowing it to go below d, or above u.

It is then possible to compute the discounted expectation of the MRPL which appears on the left-hand side of conditions (4a-c), using the following mathematical result:

Result 1. Let $\{\xi_{t}\}$ be a regulated geometric Brownian motion process, with starting value $\xi_{0}$ at time 0, dynamics $d\xi_{t} = \vartheta\xi_{t}dt + \sigma\xi_{t}dW_{t}$ in the absence of regulation, upper control barrier at u and lower control barrier at d; then,

$$
\begin{array}{r l} & E _ {0} \left\{\int_ {0} ^ {\infty} \xi_ {t} e ^ {- \lambda t} d t; \xi_ {0}, u, d \right\} \\ & = \frac {\xi_ {0}}{\lambda - \vartheta} + \frac {\xi_ {0} ^ {\alpha_ {1}} (u ^ {\alpha_ {2}} d - u d ^ {\alpha_ {2}})}{(\lambda - \vartheta) \alpha_ {1} (u ^ {\alpha_ {1}} d ^ {\alpha_ {2}} - u ^ {\alpha_ {2}} d ^ {\alpha_ {1}})} + \frac {\xi_ {0} ^ {\alpha_ {2}} (u d ^ {\alpha_ {1}} - u ^ {\alpha_ {1}} d)}{(\lambda - \vartheta) \alpha_ {2} (u ^ {\alpha_ {1}} d ^ {\alpha_ {2}} - u ^ {\alpha_ {2}} d ^ {\alpha_ {1}})} \\ & \equiv f (\xi_ {0}; u, d, \vartheta , \sigma , \lambda) \end{array}\tag{5}
$$

where $\alpha_{1}$ and $\alpha_{2}$ are the positive and negative roots of the quadratic equation $(\sigma^2 / 2)\alpha^2 + (\vartheta - \sigma^2 / 2)\alpha - \lambda = 0$ .

Proof. It is not difficult to adapt the methodology of Harrison (1985, Chapter 5, especially Corollary 4) to the case of a regulated geometric Brownian motion. $^{4}$ We formally define the regulated process $\{\xi_{t}\}$ by the relationship

$$
\xi_ {t} = \zeta_ {t} D _ {t} / U _ {t}
$$

where:

(i) $\{\zeta_t\}$ is a geometric Brownian motion, with stochastic differential $d\zeta_t = \zeta_t\vartheta dt + \zeta_t\sigma dW_t$ ( $\vartheta$ and $\sigma$ are real constants, $W_t$ is a standard Brownian motion) and initial value $\xi_0$ , $d \leq \xi_0 \leq u$ ;

(ii) $\{U_t\}$ and $\{D_t\}$ are increasing and continuous processes, with $D_0 = U_0 = 1$ ;

(iii) $\{D_t\}$ only increases when $\xi_t = d$ , and $\{U_t\}$ only increases when $\xi_t = u$ , where $u$ and $d$ are given positive real numbers;

(iv) $d \leq \xi_t \leq u$ for all $t \geq 0$ .

Considering the logarithms of $\{\xi_t, \zeta_t, U_t, D_t\}$ , the arguments in Harrison (1985, p. 22, Proposition 6) readily show that these properties uniquely identify $\{U_t\}$ and $\{D_t\}$ . These two processes maintain $\{\xi_t\}$ within the barriers using the minimum amount of control, in that control takes place only when $\{\xi_t\}$ would exit $[d, u]$ with probability one in the absence of regulation. Applying Ito's lemma to $\xi_t = \zeta_t D_t / U_t$ ,

$$
d \xi_ {t} = \frac {D _ {t}}{U _ {t}} d \zeta_ {t} + \frac {\zeta_ {t}}{U _ {t}} d D _ {t} - \frac {D _ {t}}{U _ {t} ^ {2}} d U _ {t}.
$$

Here and below, we make use of the fact that $(dU_{t})^{2}=(dD_{t})^{2}=0$ , since a non-decreasing process has finite variation. Define the function

$$
f (\boldsymbol {x}) = E _ {0} \left\{\int_ {0} ^ {\infty} e ^ {- \lambda t} \xi_ {t} d t \mid \xi_ {0} = \boldsymbol {x} \right\}.\tag{6}
$$

As $\{\xi_{i}\}$ is a Markov process in levels (Harrison (1985), p. 81), we know that this conditional expectation is in fact a function solely of the starting value. By time-homogeneity and

Ito's lemma, we have in general that

$$
\begin{array}{l} d f (\xi_ {t}) = f ^ {\prime} (\xi_ {t}) d \xi_ {t} + \frac {1}{2} f ^ {\prime \prime} (\xi_ {t}) (d \xi_ {t}) ^ {2} \\ = \left[ \vartheta f ^ {\prime} (\xi_ {t}) \xi_ {t} + \frac {\sigma^ {2}}{2} f ^ {\prime \prime} (\xi_ {t}) \xi_ {t} ^ {2} \right] d t + \sigma f ^ {\prime} (\xi_ {t}) \xi_ {t} d W _ {t} \\ + f ^ {\prime} (\xi_ {t}) \frac {\zeta_ {t}}{U _ {t}} d D _ {t} - f ^ {\prime} (\xi_ {t}) \frac {D _ {t}}{U _ {t} ^ {2}} d U _ {t}. \end{array}
$$

By property (iii), $dD_{t} = 0$ unless $\xi_{t} = d$ and $dU_{t} = 0$ unless $\xi_{t} = u$ ; thus,

$$
\begin{array}{r l} d f (\xi_ {t}) & = \{\vartheta f ^ {\prime} (\xi_ {t}) \xi_ {t} + (\sigma^ {2} / 2) f ^ {\prime \prime} (\xi_ {t}) \xi_ {t} ^ {2} \} d t + \sigma f ^ {\prime} (\xi_ {t}) \xi_ {t} d W _ {t} \\ & \quad + d f ^ {\prime} (d) (d D _ {t}) / D _ {t} - u f ^ {\prime} (u) (d U _ {t}) / U _ {t} \end{array}
$$

Now apply the Integration By Parts formula found in Harrison (1985, p. 73) to the process $\{f(\xi_t)e^{-\lambda t}\}$ , to obtain:

$$
\begin{array}{l} e ^ {- \lambda t} f (\xi_ {t}) = f (\xi_ {0}) + \int_ {0} ^ {t} e ^ {- \lambda \nu} [ \vartheta f ^ {\prime} (\xi_ {\nu}) \xi_ {\nu} + (\sigma^ {2} / 2) f ^ {\prime \prime} (\xi_ {\nu}) \xi_ {\nu} ^ {2} - \lambda f (\xi_ {\nu}) ] d \nu \\ \qquad + \int_ {0} ^ {t} e ^ {- \lambda \nu} \sigma f ^ {\prime} (\xi_ {\nu}) \xi_ {\nu} d W _ {t} + d f ^ {\prime} (d) \int_ {0} ^ {t} e ^ {- \lambda \nu} (d D _ {t} / D _ {t}) \\ \qquad - u f ^ {\prime} (u) \int_ {0} ^ {t} e ^ {- \lambda \nu} (d U _ {t} / U _ {t}). \end{array}\tag{7}
$$

Take the expectation at time 0 of (7) and let $t \to \infty$ . The left-hand side vanishes for $\lambda > 0$ , as long as $f(\xi_t)$ is bounded; the stochastic integral on the right-hand side vanishes, as long as $f'(\xi_\nu)\xi_\nu$ is bounded; and, provided that

$$
(*) \quad d f ^ {\prime} (d) = 0, \quad (* *) \quad u f ^ {\prime} (u) = 0
$$

we obtain

$$
0 = f \left(\xi_ {0}\right) + E _ {0} \left\{\int_ {0} ^ {\infty} e ^ {- \lambda \nu} \left[ \vartheta f ^ {\prime} \left(\xi_ {\nu}\right) \xi_ {\nu} + \frac {\sigma^ {2}}{2} f ^ {\prime \prime} \left(\xi_ {\nu} ^ {2}\right) \xi_ {\nu} - \lambda f \left(\xi_ {\nu}\right) \right] d \nu \right\}.\tag{8}
$$

Comparing (8) and (6), we need to find a function $f(\cdot)$ such that

$$
- \xi_ {\nu} = \vartheta f ^ {\prime} (\xi_ {\nu}) \xi_ {\nu} + (\sigma^ {2} / 2) f ^ {\prime \prime} (\xi_ {\nu}) \xi_ {\nu} ^ {2} - \lambda f (\xi_ {\nu})\tag{9}
$$

and (\*), (\*\*) are satisfied.

The general solution to differential equation (9) is

$$
f (\xi) = \frac {1}{\lambda - \mu} \left(\xi + B _ {1} \xi^ {\alpha_ {1}} + B _ {2} \xi^ {\alpha_ {2}}\right)\tag{10}
$$

where

$$
\begin{array}{l} \alpha_ {1} \equiv (1 / \alpha^ {2}) [ (\vartheta - (\sigma^ {2} / 2)) + \sqrt {(\vartheta - (\sigma^ {2} / 2)) ^ {2} + 2 \sigma^ {2} \lambda} ] \\ \alpha_ {2} \equiv (1 / \alpha^ {2}) [ (\vartheta - (\sigma^ {2} / 2)) - \sqrt {(\vartheta - (\sigma^ {2} / 2)) ^ {2} + 2 \sigma^ {2} \lambda} ] \end{array}
$$

and $B_{1}$ and $B_{2}$ are constants of integration to be determined by the boundary conditions (\*), (\*\*): these form a system of two linear equations in $B_{1}$ and $B_{2}$ , with solution

$$
B _ {1} = \frac {u ^ {\alpha_ {2}} d - u d ^ {\alpha_ {2}}}{\alpha_ {1} \left(u ^ {\alpha_ {1}} d ^ {\alpha_ {2}} - u ^ {\alpha_ {2}} d ^ {\alpha_ {1}}\right)}, \quad B _ {2} = \frac {u d ^ {\alpha_ {1}} - u ^ {\alpha_ {1}} d}{\alpha_ {2} \left(u ^ {\alpha_ {1}} d ^ {\alpha_ {2}} - u ^ {\alpha_ {2}} d ^ {\alpha_ {1}}\right)}
$$

Using these values in (10), the proof is complete.

Taking $\{\xi_{t}\}=\{\eta_{t}\},\lambda=r+\delta,\vartheta=\vartheta_{\eta},\sigma=\sigma_{\eta}$ , the result can be used in (4a) and (4c) to obtain:

$$
f (d, u, d; \vartheta_ {\eta}, \sigma_ {\eta}, r + \delta) = (w / r + \delta) - F \quad \text { if } d X _ {t} <   0\tag{4a'}
$$

$$
f (u, u, d; \vartheta_ {\eta}, \sigma_ {\eta}, r + \delta) = (w / r + \delta) + H \text { if } d X _ {t} > 0\tag{4c'}
$$

Since the marginal revenue product $\eta_{t}$ is never negative with the functional forms above, if $F \geqq w/(r + \delta)$ hiring decisions are effectively irreversible (firing is never optimal, d = 0), and a closed form solution can be found as in Bertola (1989). In general, however, (4a') and (4c') need to be solved numerically.

The optimal turnover process $\{X_{t}\}$ found by this method is a function of the $\{U_{t}\}$ and $\{D_{t}\}$ processes introduced in the proof of Result 1. These processes are well-defined, though quite unusual in that they are singular with respect to the Lebesgue measure (see the discussion in Harrison (1985), especially p. 15, Proposition 6).

Once numerical values for u and d are known, the critical employment values for hiring $(L_{H})$ and firing $(L_{F})$ can be found, as a function of the strength of demand Z and of productivity A, by inverting the MRPL:

$$
L _ {H} = Z _ {t} (\mu / u) ^ {(1 / 1 - \mu)} A _ {t} ^ {(\mu / 1 - \mu)}\tag{11a}
$$

$$
L _ {F} = Z _ {t} (\mu / d) ^ {(1 / 1 - \mu)} A _ {t} ^ {(\mu / 1 - \mu)}\tag{11a}
$$

Since $u \geq d$ , with strict inequality if $H + F > 0$ , we find that there is a range or “corridor”, around the no-cost-of-adjustment labour demand, where inaction (dX = 0) is optimal. In Figure 1, $L_{F}$ and $L_{H}$ are the two boundary labour force levels which satisfy (4a) and (4c), respectively, for a given value of $Z_{t}$ and $A_{t}$ . Suppose the firm has inherited a labour force $L_{I}$ . If $L_{I}$ is higher than $L_{F}$ the firm will fire down to $L_{F}$ ; if $L_{I}$ is lower than $L_{H}$ it will hire up to $L_{H}$ ; for $L_{I}$ between $L_{H}$ and $L_{F}$ it will keep $L_{I}$ . Employment depends on the strength of demand in this simple model (and in general on “business conditions” in the real world): but while in the case of no adjustment costs the relationship is a simple one-to-one function (the F = H = 0 line in Figure 1), in the presence of first-order adjustment costs demand can fluctuate a great deal inside the corridor (horizontally, in Figure 1) without affecting employment. To isolate the role of adjustment costs, in the following we concentrate on the width of the corridor, and the position of the firm in it, for a given level of demand.

![](images/fb0bcb96f782331706f36087b5fac8fc8e6e46eff6eb694bf2be35284f0d7c44.jpg)  
FIGURE 1  
The corridor

## F. Long run results

The hiring and firing points in (11a) and (11b) completely describe the firm's labour demand policy. However, most of the time the firm will be neither firing, nor hiring: given $Z_{t}$ and $A_{t}$ , but without information about the past history of the firm, employment could be anywhere between the hiring and firing barriers. We are then interested in finding the probability distribution of employment between the barriers, and its mean value.

The marginal revenue product process $\{\eta_{t}\}$ is regulated never to leave the closed and bounded interval $(d, u)$ and is never absorbed, hence possesses a steady state, ergodic distribution. The following result is of interest:

Result 2. The steady-state density function of the regulated geometric Brownian motion process $\{\xi_t\}$ introduced in Result 1 is

$$
f (\xi) = \frac {(\gamma - 1) \xi^ {\gamma - 2}}{u ^ {\gamma - 1} - d ^ {\gamma - 1}} 1 _ {[ d \leq \eta \leq u ]}
$$

where $\gamma \equiv 2\vartheta /\sigma^2$

Proof. Harrison (1985, p. 90) derives the steady state density for a linear Brownian motion process regulated at 0 and b, say $\{Y_{t}\}$ . Integrating, we get the corresponding cumulative distribution function:

If $0 \leq Y_{t} \leq b, \forall t$ , and

$$
d Y _ {t} = \left\{ \begin{array}{l l} \Theta d t + \Sigma d W _ {t} & \text { if } 0 <   Y _ {t} <   b \\ 0 & \text { if } Y _ {t} = 0 \text { or } Y _ {t} = b \end{array} \right.
$$

then the steady-state cumulative distribution of $\{Y\}$ is truncated exponential:

$$
F (  Y) = \left\{ \begin{array}{l l} 0, & \text {for} Y <   0 \\ (e ^ {(2 \Theta / \Sigma^ {2}) Y} - 1) / (e ^ {(2 \Theta / \Sigma^ {2}) b} - 1), & \text {for} 0 \leq Y \leq b \\ 1, & \text {for} b <   Y \end{array} \right.
$$

By Ito's lemma, $\{Y_t\} \equiv \{\ln (\xi_t / d)\}$ is a linear Brownian motion process with drift $\Theta = \vartheta - \sigma^2 / 2$ and standard deviation $\Sigma = \sigma$ , regulated at 0 and at $b = \ln (u / d)$ . We proceed to derive the steady-state cumulative distribution function of $\{\xi_t\}$ :

$$
\begin{array}{l} \text { Prob } [ \xi \leqq x ] = \text { Prob } [ \ln (\xi_ {i} / d) \leqq \ln (x / d) ] \\ = \left\{ \begin{array}{l l} 0, & \text { for   } \ln (x / d) <   0 \\ (e ^ {(2 \Theta / \Sigma^ {2}) \ln (x / d)} - 1) / (e ^ {(2 \Theta / \Sigma^ {2}) \ln (u / d)} - 1), & \text { for   } 0 \leqq \ln (x / d) \leqq b \\ 1, & \text { for   } b <   \ln (x / d) \end{array} \right. \\ = \left\{ \begin{array}{l l} 0, & \text { for   } x <   d \\ [ (x / d) ^ {\gamma - 1} - 1 ] / [ (x / d) ^ {\gamma - 1} - 1 ], & \text { for   } d \leqq x \leqq u \\ 1, & \text { for   } u <   x \end{array} \right. \end{array}
$$

where $\gamma \equiv 2\vartheta /\sigma^{2}$

Differentiating and simplifying, the proof is complete. ||

Taking $\xi_{t}=\eta_{t}$ , the result is again applicable to $\{\eta_{t}\}$ , the regulated MRPL process. Employment (the $\{L_{t}\}$ process) is non-stationary in the present framework, and fails to have a proper steady-state distribution. However, the MRPL is an ergodic and stationary function $\eta(L_{t},Z_{t},A_{t})$ of current employment, demand strength and productivity: that is, $\{L_{t},Z_{t},A_{t}\}$ are co-integrated (in logs), with the MRPL as the co-integrating function. Thus, given the current levels of Z and A, we can compute the conditional steady-state distribution of L by the change-of-variables relationship

$$
f _ {L} (L; Z, A) = f _ {\eta} [ \eta (L; Z, A) ] \frac {\partial \eta (L ; Z , A)}{\partial L}
$$

which yields

$$
f _ {L} (L; Z, A) = \frac {(\gamma - 1) (\mu A (Z / A L) ^ {1 - \mu}) ^ {\gamma - 1}}{u ^ {\gamma - 1} - d ^ {\gamma - 1}} (1 - \mu) L ^ {- 1} 1 _ {[ L _ {F} \leq L \leq L _ {H} ]}
$$

Simple integration, and use of (11a) and (11b) to substitute for $L_{F}$ and $L_{H}$ , yields the conditional mean of employment in steady state:

$$
\begin{array}{l} \bar {L} (Z, A) = \frac {\gamma - 1}{\gamma - (\mu - 2 / \mu - 1)} \\ \times \frac {u ^ {(\gamma - (\mu - 2 / \mu - 1))} - d ^ {(\gamma - (\mu - 2 / \mu - 1))}}{u ^ {\gamma - 1} - d ^ {\gamma - 1}} \mu^ {(1 / 1 - \mu)} A ^ {(1 / 1 - \mu)} Z. \end{array}\tag{12}
$$

The expression in (12) is the best guess for employment in the firm (minimizes the mean-squared error), if the available information includes the current level of demand and productivity and all the technology, demand and dynamic parameters—but nothing is known of the past history of the firm, except that it has been in operation for a sufficiently long time that the ergodic distribution well approximates the actual probability distribution function of the MRPL process. $^{5}$

## 3. ON THE EFFECTS OF FIRING COSTS

In this section we discuss how the boundary labour levels $L_{H}$ and $L_{F}$ (from (11a, b)) and average labour demand $\bar{L}$ (from (12)) depend on the size of the firing cost, and how the other parameters in the model affect such dependence, under the assumption that firing costs are significantly larger than hiring costs (as is the case in Europe—see Section 4 and the Appendix). Since we do not allow for parameter changes when we solve the firm's problem, this is an exercise in comparative dynamics, which compares firms with different and immutable firing costs. For concreteness, we focus on what would be the implications of lower dismissal costs.

## A. Firing costs and the hiring and firing points

A lower F makes both current and future firing less expensive. At times when firing occurs (so that (4a) applies), this implies that the expected MRPL of the marginal worker is higher, i.e. the firm fires more. The magnitude of this effect is large, since the current firing cost is neither uncertain nor discounted. The impact of a lower F on hiring decisions is not immediate from equation (4c), but we can rewrite it so that F appears explicitly. Let t be a hiring time, and $T(\text{a random variable as of time } t)$ be the first firing time after t; equation (4c) can be trivially rewritten to read

$$
\begin{array}{l} E _ {t} \left\{\int_ {t} ^ {T} \eta_ {\tau} e ^ {- (r + \delta) (\tau - t)} d \tau \right\} + E _ {t} \left\{e ^ {- (r + \delta) (T - t)} \int_ {T} ^ {\infty} \eta_ {\tau} e ^ {- (r + \delta) (\tau - T)} d \tau \right\} \\ = H + \frac {w}{r + \delta} \quad \text { if } d X _ {t} > 0. \end{array}\tag{13}
$$

Recall now the Strong Markov Property of (controlled) Brownian motion processes (see e.g. Harrison, 1985, p. 81):

Strong Markov Property. Let $\{Y_{\tau}\}$ be a regulated Brownian motion process and let T be the time when the Brownian motion attains for the first time after t a predetermined value. Then, the random variable T and the stochastic process $\{Y_{\tau}; \tau > T\}$ are independent.

The regulated geometric Brownian motion process $\{\eta_{\tau}\}$ has, of course, the same property, hence the second term on the left-hand side in (13) may be separated into the product of two expectations; rearranging and taking iterated expectations, we get:

$$
\begin{array}{l} E _ {t} \left\{\int_ {t} ^ {T} \eta_ {\tau} e ^ {- (r + \delta) (\tau - t)} d \tau \right\} \\ = \frac {w}{r + \delta} + H - E _ {t} \left\{e ^ {- (r + \delta) (T - t)} \right\} E _ {t} \left\{E _ {T} \left\{\int_ {T} ^ {\infty} \eta_ {\tau} e ^ {- (r + \delta) (\tau - T)} d \tau \right\} \right\}. \end{array}\tag{14}
$$

As $T$ is a firing time, we have by (4a):

$$
E _ {T} \left\{\int_ {T} ^ {\infty} \eta_ {\tau} e ^ {- (r + \delta) (\tau - T)} d \tau \right\} = \frac {w}{r + \delta} - F.\tag{15}
$$

Substituting the (non-stochastic) right-hand side of (15) into (14), (4c) is finally reduced to

$$
\begin{array}{l} E _ {t} \left\{\int_ {t} ^ {T} \eta_ {\tau} e ^ {- (r + \delta) (\tau - t)} d \tau \right\} \\ = \frac {w}{r + \delta} \left(1 - E _ {t} \left\{e ^ {- (r + \delta) (T - t)} \right\}\right) + H + E _ {t} \left\{e ^ {- (r + \delta) (T - t)} \right\} F \quad \text { with } d X _ {t} > 0, d X _ {T} <   0, T > t. \end{array}
$$

In words, the firm should hire a marginal worker when the revenue she is expected to provide before she is fired (or quits) equals the present value of her wages while in the firm, plus the hiring cost, plus the firing cost discounted to the present from the (random) firing time T. The last term is the “shadow hiring cost” component of firing costs.

Lower firing costs will make the firm less reluctant to hire ( $L_H$ increases); but the larger $F$ , the smaller is this effect. The reason is that the larger $F$ , the longer is tenure (it is more likely that $T-t$ will be large) and the closer to zero is the expected discount factor multiplying $F$ . Thus, a given reduction in $F$ does not reduce the right-hand side of $(4c'')$ by much. Large values of $r$ induce the firm to behave myopically, and large values of $\delta$ make it very unlikely that firing will ever need to take place.

Figure 2 depicts (using realistic parameter values—see section 4) the asymmetry in the impact of F on the labour demand boundaries. And Figure 3 plots the steady-state density of $\{\eta_{t}\}$ for different firing costs, taking $\sigma_{z}=0\cdot25$ for clarity. With positive expected growth and labour attrition, $\vartheta_{\eta}>0$ and the distribution is skewed towards the hiring barrier (the firm hires much more often than it fires). This makes the large effects of F on the firing boundary relatively unimportant: once firing costs are large, the firm will very seldom be near the firing barrier.

![](images/491095bac5bdcb0cb2eeb17664263e8e1cdf995aac15c971fafac326c3d96ff1.jpg)  
FIGURE 2  
Firing cost effect. Other parameters: $\mu = 0\cdot 7$ $\vartheta_{z} = 0\cdot 02$ $\vartheta_{a} = 0\cdot 02$ $\sigma_z = 0\cdot 12$ $H = 0\cdot 083$ $w = 1$ $r = 0\cdot 10$ $\delta = 0\cdot 10$

![](images/d837e84c4391b1309b044c7a4d494ceeb0aa7064e700ab146fc86ef0c0b85ea9.jpg)  
FIGURE 3  
Density of MRPL. Other parameters: $\mu = 0 \cdot 7$ , $\vartheta_{z} = 0 \cdot 02$ , $\vartheta_{a} = 0 \cdot 02$ , $\sigma_{z} = 0 \cdot 25$ , H = 0·083, w = 1, r = 0·10, $\delta = 0 \cdot 10$

## B. Average labour demand

The dashed line in Figure 2 plots $\bar{L}$ , the steady-state mean of labour demand for a given value of A and Z, as a function of F. For realistic parameter values, the size of firing cost has practically no influence on average steady-state labour demand: however, average labour demand (for given $A_{t}$ and $Z_{t}$ ) is increasing in F, and this is noticeable when the attrition and growth rates are small and uncertainty is large (see Figure 4, where $\delta = \vartheta_{z} = \vartheta_{a} = 0$ and $\sigma_{z} = 0 \cdot 25$ ). This is quite surprising, at first sight: we are raising firing costs and keeping the wage fixed, hence increasing the cost of labour, and we would expect the firm to use labour more sparingly. But firing costs prevent firing so much more than hiring that they increase average employment.

Asymmetric adjustment costs and a positive discount rate produce a ratchet effect: the firm knows that marginal workers may one day have a low MRPL and/or firing costs will have to be paid, but this possibility is heavily discounted since hiring occurs in good times, and bad times are far into the future. Expost, firing is less likely to occur if firing costs are large, and so average employment increases. Conversely, larger hiring costs decrease average labour demand in our model, and marginal employment subsidies (which make for smaller H) increase it.

![](images/85c8175f7bacf28e80d1cf21ed05a86d722f94427e8511dc6baf505b7b9a1b65.jpg)  
FIGURE 4  
Increasing mean. Other parameters: $\mu = 0\cdot 7$ $\vartheta_{z} = 0$ $\vartheta_{a} = 0$ $\sigma_z = 0\cdot 25$ $H = 0\cdot 083$ $w = 1$ $r = 0\cdot 10$ $\delta = 0$

![](images/5267f5295a931acf81623babc239adad9c77b90ac0afe1b0c203c4905913e654.jpg)  
FIGURE 5  
$F$ and $\sigma$ . Other parameters: $\mu = 0\cdot 7$ , $\vartheta_z = 0\cdot 02$ , $\vartheta_a = 0\cdot 02$ , $H = 0\cdot 083$ , $w = 1$ , $r = 0\cdot 10$ , $\delta = 0\cdot 10$

## C. Other parameters

Intuitively, higher demand growth, productivity growth and attrition rates dampen the impact of firing costs on the hiring propensity of firms. The most interesting interaction is the one between the magnitude of firing costs and the degree of uncertainty about the future evolution of demand, which is illustrated in Figure 5: firing costs are more relevant the more uncertain is the firm's outlook. We argue in the next section that some features of the evolution of industrial employment in Europe can be understood in light of these results.

## 4. FIRING COSTS AND EMPLOYMENT IN EUROPE

## A. Firing costs in Europe

In many European countries, individual dismissal legislation protects workers from being “unfairly” fired. The underlying notion is that the employment relationship is permanent, and a dismissal is fair only if caused by the employee’s gross misconduct or lack of qualifications, or by economic reasons (redundancy). The first category allows for summary dismissal without compensation, but requires expensive labour court procedures if the fired worker appeals, and redundancies involve costly procedures (for a summary see Piore (1986) or Emerson (1988)). All costs are avoided if the worker quits. $^{6}$

As to the evolution over time, most employment security provisions were introduced in the 1960's, and reinforced during the late 1960's and early 1970's, years of social unrest. In France and in the U.K. job security was further reinforced around 1975, during the post-Oil Shock crises. Unions also showed a strong opposition to mass firings throughout the 1970's. Finally, in the 1980's, the concern with labour market inflexibility has prompted new laws intended to lower firing costs and allow for more unstable forms of employment (see OECD (1986b)), and the attitude of unions towards dismissals eased as well.

Several features of the European employment record point to the relevance of firing costs. The steady increase in unemployment since 1973 resulted from a growing labour force and a flat employment level, the latter being the net outcome of declining agricultural and industrial employment and a slowly rising employment in services. In the last fifteen years, new jobs in Europe have been created mainly by small firms and (except in Italy) they are part-time and fixed-term. Also, labour turnover rates—for both accessions and separations—have fallen considerably. As a consequence, the composition of unemployment has shifted towards the unskilled, the young and the long-term unemployed. $^{7}$

By these indicators, European unemployment appears to be a consequence of low job creation more than of excessive job destruction. The interest in firing costs comes from their consistency with the stylized facts reviewed above. The oil shock of 1973 made firms want to stop hiring, and to dismiss more—but high firing costs induced them to reduce employment by attrition rather than by mass firings, while increased uncertainty discouraged both firing and hiring: hence the dramatic fall in turnover $^{8}$ and the stagnant employment level. With low flows in and out of jobs, both the duration of unemployment and youth unemployment have to increase. Finally, with the increased importance of firing costs, jobs not covered by employment protection legislation should increase at the expense of those covered by it: hence the rise in small-firm, part-time and fixed-term contract jobs.

## B. The two regimes

The model we propose is particularly suited to a quantitative discussion. We proceed to provide rough estimates for all of its parameters, which are readily interpreted in terms of real-world quantities.

We take the first oil price shock as a watershed between two distinct “regimes”. Before 1973 demand growth was quick and steady, productivity growth was high and workers were not afraid of quitting, because jobs could easily be found. In contrast, after 1973 demand growth became low and more volatile, productivity slowed down and workers became reluctant to quit because of the difficulty in finding jobs. Finally, around 1975, labour security provisions were tightened by governments and unions trying to avoid massive dismissals. We assume the oil shock to have been completely unexpected, an order of magnitude larger than all of the shocks in the period before and after it, and accompanied by a change of dynamic parameters.

We define the years from 1961 to 1973 as the first regime and 1975 to 1986 as the second regime: we exclude 1974, to have a cleaner separation of the two regimes. Table 1 shows the sample period averages for the two regimes. $\vartheta_{z}$ and $\sigma_{z}$ are obtained from the industrial production index, which we take to be a broad indicator of manufacturing firms' business condition. $\sigma_{z}$ is equal to three times the standard deviation for the industrial

TABLE 1  
Parameter values

<table><tr><td rowspan="2">Regimea</td><td colspan="2">France</td><td colspan="2">Germany</td><td colspan="2">Italy</td><td colspan="2">United Kingdom</td></tr><tr><td>1</td><td>2</td><td>1</td><td>2</td><td>1</td><td>2</td><td>1</td><td>2</td></tr><tr><td> $\vartheta_z$ </td><td>5·5</td><td>0·7</td><td>4·8</td><td>1·4</td><td>6·2</td><td>1·2</td><td>2·9</td><td>1·0</td></tr><tr><td> $σ_z$ </td><td>6·5</td><td>12·4</td><td>11·4</td><td>10·5</td><td>10·0</td><td>16·2</td><td>8·6</td><td>11·6</td></tr><tr><td>δ</td><td>12·7</td><td>7·9</td><td>22·0</td><td>14·1</td><td>14·7</td><td>6·5</td><td>22·7</td><td>12·7</td></tr><tr><td> $\vartheta_a$ </td><td>4·9</td><td>2·0</td><td>4·6</td><td>2·9</td><td>5·1</td><td>2·4</td><td>3·4</td><td>3·7</td></tr><tr><td>F</td><td>0·687</td><td>0·916</td><td>0·562</td><td>0·750</td><td>0·812</td><td>1·083</td><td>0·187</td><td>0·250</td></tr></table>

Notes:  
$^{a}$ Regime 1 is 1961 to 1973, Regime 2 is 1975 to 1986.  
Other parameter values: $r = 15$ , $H = 1$ month's wages (i.e. 0·083).  
Parameters are in percentage terms, at annual rate; hiring and firing costs are in terms of years of wages; $\mu$ is set to 0.6.  
For sources, see Appendix.

8. The hiring and firing points are spread further apart if uncertainty is larger. As a referee has pointed out, this does not immediately imply that hiring and firing should be more infrequent, since the likelihood of larger changes in desired employment also increases. We have not derived an expression for turnover per unit time in our model. However, if the barriers were moved so as to maintain (or reduce) the frequency and size of adjustment prevailing in a low-uncertainty regime, the concavity of the revenue function would make for larger revenue losses in the inaction region. As the firm chooses a point on the emerging tradeoff between lost revenues and increased turnover costs, more turnover should result.

sector as a whole, as a way to capture the fact that firms suffer from idiosyncratic shocks that are averaged out in the aggregate data (for the U.S., this has been documented by Romer (1987)). The estimate of $\delta$ comes from several sources, and we derive rough proxies for F from legislation and actual data (see the Appendix).

With two exceptions ( $\sigma_{z}$ in Germany and $\vartheta_{a}$ in U.K.) the stylized facts are borne out by the data. Given the simplicity of the model and of the estimating procedures, the results we are about to present should of course be taken with caution. $^{9}$

Table 2 shows first how each parameter change would, in isolation, affect $L_{H}$ and $L_{F}$ , and then the total impact of the regime change. $L_{H}$ is affected mostly by $\sigma_{z}$ : due to increased uncertainty, firms have a lower labour force before they start hiring. On the other hand, the reductions in $\vartheta_{z}$ , $\vartheta_{a}$ and $\delta$ make $L_{F}$ fall. With lower expected demand and productivity growth, and less quitting, firms start firing sooner. The increase in $\sigma_{z}$ makes firms be more cautious, so this (small) effect goes in the opposite way, as does the increase in F, which is the single most important determinant of $L_{F}$ .

TABLE 2  
Effects of the change in regime on $L_{F}$ and $L_{H}$ (\%)

<table><tr><td rowspan="2"></td><td colspan="2">France</td><td colspan="2">Germany</td><td colspan="2">Italy</td><td colspan="2">United Kingdom</td></tr><tr><td> $L_H$ </td><td> $L_F$ </td><td> $L_H$ </td><td> $L_F$ </td><td> $L_H$ </td><td> $L_F$ </td><td> $L_H$ </td><td> $L_F$ </td></tr><tr><td> $\vartheta_z$ </td><td>-0·2</td><td>-10·4</td><td>-0·2</td><td>-5·8</td><td>-0·4</td><td>-11·0</td><td>-0·1</td><td>-2·1</td></tr><tr><td> $\sigma_z$ </td><td>-2·1</td><td>0·1</td><td>0·3</td><td>-0·0</td><td>-2·8</td><td>0·1</td><td>-1·0</td><td>0·1</td></tr><tr><td>δ</td><td>0·8</td><td>-14·7</td><td>1·0</td><td>-19·2</td><td>1·0</td><td>-26·8</td><td>1·5</td><td>-12·4</td></tr><tr><td> $\vartheta_a$ </td><td>-0·2</td><td>-9·4</td><td>-0·2</td><td>-4·4</td><td>-0·3</td><td>9·0</td><td>0·0</td><td>0·5</td></tr><tr><td>F</td><td>0·0</td><td>32·1</td><td>0·0</td><td>35·3</td><td>0·0</td><td>43·7</td><td>0·0</td><td>11·5</td></tr><tr><td>All</td><td>-4·3</td><td>-17·3</td><td>0·8</td><td>-10·9</td><td>-6·8</td><td>-27·8</td><td>-0·2</td><td>-6·5</td></tr></table>

The effects on the hiring barrier are smaller than those on the firing barrier. This is reasonable since the fall in $\vartheta_{z}$ , $\vartheta_{a}$ and $\delta$ all make firing costs more important and hiring costs less relevant. Still, the effect of higher uncertainty and lower growth on the hiring boundary is far from negligible: in France and Italy, where firing costs are more important, the change in the parameters induces a 4–7% lower marginal desired employment in our model, with the wage and the demand level given. Although we do not model the supply side of the labour market, and real wage stickiness is of course necessary for any unemployment pattern to be observed, this increased reluctance to hire can probably explain the prolonged high levels of unemployment even in comparatively strong economic environment of the late 1970's and mid-1980's: this is precisely the point stressed by Blanchard et al. (1986).

Table 2 does not report results on the steady-state average labour demand, because it is hardly affected by the parameter changes—except marginally for the variance and more importantly for the attrition rate. The combined effect is an increase in the mean:

firms are on average closer to the firing barrier in regime 2 than in regime 1, and this more than offsets the downward shift in the firing barrier (the percentage changes are: France, 1·8%, Germany, 1·7%; Italy, 4%; and U.K., 2·2%). Recall that these computations take demand and productivity level as given, and that these variables did have adverse realizations in the 1970's and 1980's.

We checked the robustness of the results by perturbing all our parameter estimates. We do not report the details, but the main conclusions are:

—The fall in $L_{H}$ is robust to most parameter values, but somewhat sensitive to the values of $\sigma$ , $\delta$ and H; the fall in $L_{F}$ is quite sensitive to all parameters, specially to F.

—If volatility at the firm level is higher than we assume, $L_{H}$ falls more and $L_{F}$ falls less than in the baseline, which accords with the European experience (hiring freeze, not much firing).

## C. Implications for the European experience

We now explore the implications of our model for the behaviour of labour demand in Europe. We conduct the analysis at two levels: first, we discuss the change in the steady-state distribution of the MRPL inside the corridor caused by the regime change; then, we offer an informal treatment of the dynamics in our model, both those caused by fluctuations in the business conditions (Z in the model above) within a regime, and those following the regime transition.

The impact of higher firing costs on the steady-state average labour demand is almost negligible with the parameters in our Table 2 baselines (which are realistic for the industrial sector of those European economies). But the effect on the ergodic mean of the large fall in the attrition rate is high (from 1% in France to 2·1% in the U.K.): in the new environment, firms are much more reluctant to hire, but now hired workers quit much more rarely. The positive impact on the long-run mean is also magnified by the higher degree of uncertainty.

From the discussion of the long-run properties, it would appear that our model does not constitute a new explanation of the poor European employment performance in the 1970's and 1980's: the changes in the stochastic environment of firms all tended to lower the average MRPL and to raise the mean labour demand given wage, productivity and demand. To explain the European malaise of the last fifteen years, we still have to rely on adverse developments in traditional determinants of labour demand: demand, product wages, and productivity. But the relationship between these variables and employment is not a simple, static one in the presence of adjustment costs, and our model can contribute an interpretation of the dynamic evolution of employment in the recent past.

Consider first the dynamic behaviour of employment within a regime: firing costs are clearly not always harmful for employment. They reduce labour demand in good times (as the firm requires a higher marginal revenue product to start hiring), but increase labour demand in bad times. Employment is actually higher on average for a given path of exogenous variables, and adjustment of employment to exogenous shocks is more sluggish in an economy with high firing costs: the employment performance of economies where firing costs are large should be dynamically different. The results in Bertola (1990) provide some empirical support for this view: the ranking of various countries in terms of employment variability and responsiveness to exogenous events is inversely related to the stringency of their labour market regulations. More generally, the slow speed of adjustment of labour repeatedly found by researchers (see Nickell (1986)) may be reflecting not the smooth path originated by quadratic adjustment costs, but the inaction of firms inside the corridor.

We can also discuss the dynamics implied by a regime change: what happens if a large, aggregate negative shock occurs, and at the same time the parameters of the stochastic process and the firing costs are suddenly and unexpectedly changed, as we think was the case in the early 1970's?

Assuming that by the time of the regime change firms were distributed between the barriers according to the steady-state distribution (shaped like the one plotted in Figure 3), most firms would be close to the hiring barrier. In the aftermath of the first oil price shock, the negative change in demand, wages, productivity would shift the whole distribution towards the firing barrier, but only a small number of firms would immediately fire, given the concentration near the hiring barrier and the higher firing cost. Thus, given a slowly-adjusting product wage, employment would certainly have been lower in mid-70s Europe had high firing costs not prevented firms from shedding redundant workers.

Since the bulk of firms that used to be close to the hiring point before the oil shock were carried far from it by the negative change in business conditions, and the hiring barrier itself was shifted away, in the ensuing years most firms would find their labour force too high and would just let attrition reduce it. Given the sharply reduced quit rate, it took a long time to bring firms back to the hiring barrier. Some firms, on the other hand, were firing. Changes in aggregate business conditions (demand and real wages) moved the centre of the distribution between the new hiring and firing barriers in the seventies and eighties—but mild recoveries were, in this framework, not large enough to bring about significant job creation.

## 5. CONCLUSIONS AND ISSUES FOR FUTURE RESEARCH

We have proposed a partial equilibrium analysis of labour demand in the presence of linear firing (and hiring) costs, taking explicit account of dynamics and uncertainty. In an application, we have attempted to evaluate how lower expected growth and higher uncertainty in post-oil shock Europe affected a typical firm's employment policy.

Our results suggest that dynamics and uncertainty must be taken into consideration when modelling employment dynamics in Europe: the highly regulated nature of European labour markets constrains the flexibility of firms' employment policies in such ways that hiring a worker is definitely a risky proposition, and the degree of uncertainty about the future is a crucial parameter in the firm's problem.

We find that the magnitude of firing costs affects the firing policy of the firm much more dramatically than its hiring policy or its average employment levels, given the path of exogenous variables. The effect of firing costs depends on the environment: after the first oil shock, the fall in demand and productivity growth rates, and the increase in volatility made these costs more important. Still, (unexpected) reductions of firing costs should insignificantly increase firms' marginal propensity to hire, and strongly affect their willingness to fire. This implication would seem to be confirmed by the bout of firing in the U.K. in 1980–1982, after flexibility measures were put up starting in 1979, and by the lack of an appreciable increase in hiring after similar measures were established in Germany (1985) and France (1986).

The model of this paper raises several issues, and should prove a useful first step in many interesting directions for future research. We do find that labour demand by a given firm is more stable, and higher on average, if firing costs are large. If demand fluctuations were not due to smoothly functioning markets but to Keynesian coordination failures, it is at least conceivable that high firing costs could improve workers' welfare in a second-best world: they tend to increase employment in bad times, and to increase its long-run average level. But the lower flexibility of production decreases profits and the value of the firm; this introduces income distribution issues if the firms' owners are in fact, as a group, distinct from the workers—and might reduce capital accumulation and average employment, if the creation and destruction of firms were endogenized in a more complete model. Desirable employment stabilization has in effect to be traded off against undesirable productive inefficiency: given that intersectoral mobility is costly, higher firing costs shift the burden of adjustment from workers to employers. Firing costs also hamper productive efficiency when employers are imperfectly informed about the quality of individual workers: in particular, European laws make it hard for employers to dismiss incompetent workers, who are on the other hand the less likely to quit.

Our model provides, we think, a useful framework for discussing the effects of institutional constraints on a firm's employment policies under uncertainty. Much theoretical and empirical work will be needed to precisely pin down the relevance of this paper's insights, to provide a more realistic model of the firm, and to extrapolate our results on individual firms to the macroeconomy. The set of techniques proposed in this paper can be used, for example, to study the economics of marginal employment subsidies programmes (hiring costs reductions). The research agenda includes modelling less flexible productive structures for the firm, uncertainty about firing costs, capital/labour substitution with interrelated employment and investment policies, and aggregation (with attention to idiosyncratic uncertainty). Most importantly, future research should model optimal labour supply as well, either using a search-theoretic framework or modelling wage- and firing-cost setting as a bargaining process. In particular, the model presented here should provide a useful starting point for developing a fully dynamic insider-outsider theory of wage and employment determination.

## APPENDIX

## Sources and procedures for parameter values

## (A) Parameters other than hiring and firing costs

$\vartheta_{z}$ : Average percentage change in the first differences of the logarithm of the index of industrial production (International Monetary Fund, International Financial Statistics (IFS) tape).

$\sigma_{z}$ : Three times the average standard deviation of the first differences of the logarithm of the index of industrial production (IFS tape).

δ: Data on voluntary quits are hard to find, since quits are usually not distinguished from fires in official statistics. We have to rely on rough proxies. France (manufacturing) and Germany (whole economy): two thirds and one half of the separations rate (for the years available) in regimes 1 and 2, respectively (to capture the procyclical behaviour of quits); from OECD (1986b). Italy (industry): Dell'Aringa (1988) (data on quits in firms with 10 workers or more, 1960–1973, and with 50 workers or more, 1974–1986. His numbers may fail to take retirements into account); U.K. (whole economy): Burgess and Nickell (1987).

$\vartheta_{a}$ : Average difference between the change in the first differences of the logarithm of the index of industrial production and the logarithm of the index of industrial employment (IFS tape, for the U.K. the source is OECD, 1987b).

r: Required rate of return on capital or profit rate. Set to 15% for both regimes: roughly the right order of magnitude for industrial stock. Note that the value function may fail to converge for lower r.

$\mu$ : Inverse of the markup factor. Set to 0·6, which is the average of the estimates of this parameter in Burda (1987) for the four countries.

(B) Hiring costs: We only have data for training costs. Calculations on data in Nollen (1987) give a maximum value of 6·6% of the average annual wage as the average training cost in Germany and 5·5% in the U.K., the latter not including on-the-job-training nor wages lost. We set H to 0·083 (1 months' pay).

## (C) Firing costs:

(a) Notice period: The laws require a number of days per year of service (p.y.o.s) with the firm. In terms of the cost, we equate one month of notice with one month of wage. Since the worker will be producing during the notice period this is an upper bound, equal to the payment in lieu of notice that can be made.

(b) Expected dismissal cost: This is equal to:

$$
F = N + \left(1 - P _ {a}\right) S P + P _ {a} \left\{\left(1 - P _ {u}\right) (S P + L C) + P _ {u} (U P + L C) \right\}
$$

where N is the notice cost, $P_{a}$ is the probability of the dismissal being appealed to the labour courts, $P_{u}$ is the probability that the dismissal is ruled unfair, SP is the severance payment, LC are legal costs from going to court and UP is the payment for an unfair dismissal (we ignore the rare cases where reinstatement of the worker is mandated). We only have information on legal costs for the U.K.: Daniel and Stilgoe (1978) quote data equivalent to 1·8 to 5·6 months pay for these. We take 2 months' pay for all countries.

The estimates for the components of dismissal costs are presented in Table A1. We do not have data on the actual rise of F in the seventies; we set the increase to 33% when solving the model.

TABLE A1

<table><tr><td></td><td>France</td><td>Germany</td><td>Italy</td><td>United Kingdom</td></tr><tr><td>NP</td><td>2 months:Individual period= 2 monthsCollective consultation:1-3 months</td><td>1·5 months:Minimum for white collar workers with up to 5 years of service</td><td>3 months:White collar:Consultation= $\frac{1}{2}$ -4 monthsGovernment: 1 month</td><td>1·5 months:1 week p.y.o.s.Tenure profile for 1984 from from [5]Collective: 3 mos.</td></tr><tr><td>SP</td><td>9 months&#x27; payLaw: 0·675 of wage plus 10% month&#x27;s pay p.y.o.s. from [8]. 1978 tenure profile from [6]</td><td>7 months&#x27; payMean of the distribution in [7]</td><td>9·5 months&#x27; pay1 month p.y.o.s.1978 tenure profile from [5]</td><td>1·5 months&#x27; payin 1979 from [4]4-5 weeks1969-1977</td></tr><tr><td> $P_a$ </td><td>5%</td><td>6·6%: From [3], Prob (contested| works council exists)=0·1 (1977)From [7],Workers covered by a works council =66% (1978)</td><td>4·25%:for 1978-1980from [3]</td><td>9·23%:for 1983from [3]</td></tr><tr><td> $P_u$ </td><td>25%</td><td>40%:Cases where no compromise was reached (1981), from [7]</td><td>24%:Cases not dismissed: 40%Dismissals declared unfair: 59%1978-1980 from [3]</td><td>11%:8·18% in 1976 from [2];11·06% in 1983 from [3]</td></tr><tr><td>UP</td><td>1 year</td><td>10 months&#x27; pay:1 month p.y.o.s.from [1]; 1978 average tenure=10 years from [5]</td><td>1 year&#x27;s pay:not less than 5 months&#x27; pay, from [1]</td><td>2 months&#x27; pay:6·75 weeks&#x27; pay=Mean for 1972-1977 from [4]</td></tr></table>

Notes: p.y.o.s.=per year of service.  
[1]: Emerson (1988); [2]: European Industrial Relations Review (1977).  
[3]: Gennard (1985); [4]: Nickell (1979); [5] OECD (1986b).  
[6]: OECD (1987a); [7]: Sengenberger (1985); [8]: Reynaud-Cressent (1986).

BLANCHARD, O. J. et al. (1986), “Employment and Growth in Europe: A Two Handed Approach”, in Blanchard, O. J. et al. (eds.) Restoring Europe’s Prosperity (Cambridge, Mass.: The MIT Press).

Acknowledgement: We thank Olivier Blanchard, Ricardo Caballero, Rudiger Dornbusch, Stanley Fischer, the referees and an editor for helpful comments on earlier drafts. Any errors are our own. Financial support is gratefully acknowledged: to Samuel Bentolila from Fundación del Banco Exterior de España; to Giuseppe Bertola from Consiglio Nazionale delle Ricerche, Progetto Finalizzato “Struttura ed Evoluzione dell’Economia Italiana”, Contratto No. 87.01644.53.

## REFERENCES

BENTOLILA, S. (1987), “The Labor Demand Side of European Unemployment: The Role of Adjustment Costs” (Mimeo., Massachusetts Institute of Technology, Cambridge, Mass.).

BERTOLA, G. (1989), “Irreversible Investment” (Mimeo., Massachusetts Institute of Technology, 1987; revised, June 1989, Princeton University).

BERTOLA, G. (1990), “Job Security, Employment and Wages”, European Economic Review (forthcoming).

BURDA, M. C. (1987), “Monopolistic Competition, Costs of Adjustment and the Behavior of European Unemployment” (unpublished Ph.D. dissertation, Harvard University, Cambridge, Mass.).

BURGESS, S. and NICKELL, S. J. (1987). “Turnover in U.K. Manufacturing” (Mimeo., Institute of Economics and Statistics, Oxford University, Oxford).

CAPLIN, A. and KRISHNA, K. (1986), “A Simple Dynamic Model of Employment” (Mimeo., Harvard University, Cambridge, Mass.).

DANIEL, W. W. and STILGOE, E. (1978) The Impact of Employment Protection Laws (London: Policy Studies Institute).

DELL'ARINGA, C. (1988), “Labour Market Flexibility: The Case of Italy” (Paper No. 1, CRELI, Università Cattolica, Milano 1988).

DIXIT, A. K. (1989), “Hysteresis, Import Penetration, and Exchange Rate Pass-through”, Quarterly Journal of Economics, 104, 206–228.

EMERSON, M. (1988), “Regulation or Deregulation of the Labour Market: Policy Regimes for the Recruitment and Dismissal of Employees in the Industrialized Countries”, European Economic Review, 32, 775–817. European Industrial Relations Review (1977), “Unfair Dismissal Statistics”, 48.

FLANAGAN, R. J. (1987), “Labor Market Behavior and European Economic Growth”, in Lawrence, R. Z. and Schultze, C. L. (eds.) Barriers to European Growth. A Transatlantic View (Washington D.C.: The Brookings Institution).

GAVIN, M. K. (1986), “Labor Market Rigidities and Unemployment. The Case of Severance Costs” (International Finance Discussion Paper No. 184, Washington, D.C.).

GENNARD, J. (1985), “Job Security: Redundancy Arrangements and Practices in Selected OECD Countries” (Mimeo., Organization for Economic Cooperation and Development, Paris).

GIERSCH, H. (1985), “Eurosclerosis” (Kiel Discussion Papers No. 112, Kiel).

HARRISON, J. M. (1985) Brownian Motions and Stochastic Flow Systems (New York: John Wiley and Sons).

HOLT, C. C. et al. (1960), Planning Production, Inventories, and Work Force (New Jersey: Prentice-Hall).

KELSEY, D. (1986), “Labour Demand with Transactions Costs” (Mimeo., Churchill College, Cambridge).

KEMP, M. C. and WAN, H. Y., Jr. (1974), “Hysteresis of Long-run Equilibrium from Realistic Adjustment Costs”, in Horwich, G. and Samuelson, P. A. (eds.) Trade, Stability and Macroeconomics. Essays in Honor of Lloyd A. Metzler (New York: Academic Press).

LEBAN, R. and LESOURNE, J. (1980), “The Firm’s Investment and Employment Policy Through a Business Cycle”, European Economic Review, 13, 43–80.

NICKELL, S. J. (1978), “Fixed Costs, Employment and Labor Demand Over the Cycle”, Economica, 45, 329–345.

NICKELL, S. J. (1979), “Unemployment and the Structure of Labor Costs”, in Brunner, K. and Metzler, A. H. (eds.) Journal of Monetary Economics (Supplement), 11, 187–222.

NICKELL, S. J. (1986), “Dynamic Models of Labour Demand”, in Ashenfelter, O. and Layard, R. (eds.) Handbook of Labor Economics, Vol. 1 (Amsterdam: North Holland).

NOLLEN, S. D. (1987), “The Training Market in the United States, Britain and Germany” (Mimeo., Georgetown University, Washington, D.C.).

OECD (Organization for Economic Development and Cooperation) (1986a) Employment Outlook (Paris: OECD).

OECD (1986b) Flexibility in the Labor Market. The Current Debate, (Paris: OECD).

OECD (1987a) Economic Outlook (Paris: OECD).

OECD (1987b) Labor Force Statistics (Paris: OECD).

OI, W. (1962), “Labor as a Quasi-Fixed Factor”, Journal of Political Economy, 70, 538–555.

PINDYCK, R. S. (1988), “Irreversible Investment, Capacity Choice, and the Value of the Firm”, American Economic Review, 78, 969-985.

PIORE, M. (1986), “Perspectives on Labor Market Flexibility”, Industrial Relations, 25, 146–166.

PISSARIDES, C. (1986), “Unemployment and Vacancies in Britain”, Economic Policy, 3, 499–548.

REYNAUD-CRESSENT, B. (1986), “Diversité de la Relation Salariale de Branches et Codification Des Conventions Collective”, in Salais, R. and Thevenot, L. (eds.) Le Travail. Marches, Regles, Conventions (Paris: Insee-Economica).

ROMER, C. (1987). “Changes in the Cyclical Behavior of Individual Production Series” (Mimeo., National Bureau of Economic Research, Cambridge, Mass.).

SENGENBERGER, W. (1985), “Labor Market Flexibility in Germany” (Mimeo., Organization for Economic Cooperation and Development, Paris).

SARGENT, T. (1978), “Estimation of Dynamic Labor Demand Schedules under Rational Expectations”, Journal of Political Economy, 86, 1009–1044.

SOLOW, R. M. (1968), “Short Run Adjustment of Employment to Output”, in Wolfe, J. N. (ed.), Value, Capital and Growth: Papers in Honour of Sir John Hicks (Edinburgh: Edinburgh University Press).