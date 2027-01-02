---
title: "Perfect Quantum Encrypted Cloning: Share Dimension and Clifford Realizations"
authors:
  - Yingxian Hui
  - Yuwen Huang
collection: publications
category: conferences
permalink: /publication/perfect-quantum-encrypted-cloning
excerpt: "Proves no single-qubit-share protocol achieves exact recovery and zero leakage for odd n, gives a qutrit construction (minimum share dimension 2 for even n, 3 for odd n), and constructs two-qubit-block CX-only circuits with linear count, logarithmic depth, and a 180-theorem Lean 4 formalization."
date: '2027-01-02'
status: Submitted
venue: "IEEE International Symposium on Information Theory (ISIT 2027)"
paperurl: https://github.com/YuwenHuang0/perfect-quantum-encrypted-cloning/blob/main/paper/hui_huang_isit2027_extended.pdf
codeurl: https://github.com/YuwenHuang0/perfect-quantum-encrypted-cloning
topic: quantum-info
sole_corresponding: true
---

For any positive integer $n$, quantum encrypted cloning maps an unknown quantum input state into $2n$ quantum subsystems, called shares, arranged as $n$ encrypted copies paired with $n$ key subsystems forming a single-use decryption key, so that any one copy with the key recovers the state. A subset of these $2n$ shares is called authorized if it contains at least one complete copy-key pair and at least one share from every other pair.

We prove that for every odd $n$, no single-qubit-share protocol achieves exact recovery and zero leakage for a single-qubit input state, and we construct a three-level (qutrit) protocol achieving both for every $n \geq 1$. Together with the even-$n$ Yamaguchi-Kempf (YK) protocol, the minimum common share dimension is two for even $n$ and three for odd $n$. For qubit hardware, we build a two-qubit-block $\mathbb{F}_4$ stabilizer protocol for any two-qubit (hence single-qubit) input and every $n \geq 1$ that uses only controlled-$X$ gates after Bell-pair preparation, with linear gate count and logarithmic depth. A companion Lean 4 development contains 180 machine-checked theorems and lemmas covering key algebraic, combinatorial, and circuit-counting arguments, with no `sorry` declarations or custom axioms, accompanied by multi-platform hardware-calibrated benchmarks in [the public repository](https://github.com/YuwenHuang0/perfect-quantum-encrypted-cloning).
