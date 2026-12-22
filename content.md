---
subtitle: A proposal to give Bitcoin an early warning of an ECC break with canary wallets.
updated: Dec 22 2026
---

An important step for Bitcoin is knowing when its security margin is shrinking. While we
are not aware of any substantiated evidence for an ECC break, caution and planning are
still reasonable, and the first public sign should not be someone's stolen coins.

**Washstone** is a proposal that gives Bitcoin an early warning of an ECC weakness in the
least invasive way. It adds deliberately weak curves, `secp160k1` and `secp192k1`, so
anyone can build **canary wallets** that should logically fall long before secp256k1.
It is designed as a companion to [Hashstone](https://hashstone.org) and [the Waystone
proposal](https://delvingbitcoin.org/t/waystone-bitcoin-cryptography-upgrade-proposal/3789):
they prepare the migration, Washstone supplies the evidence for it.

Our view is that Bitcoin would be better served by a measurable, opt-in signal than by
arguing about hypothetical breaks.

A chief goal is to retain the existing security guarantees and functionality of Bitcoin
in a new context where weak-curve canaries can be used in an opt-in manner as
**additive information**.

**Note:** Washstone is an independent project that mirrors the form and structure of
Hashstone so the two can be compared section by section. It is not affiliated with
Hashstone, Hashcover or Waystone. A canary is not a security feature. Never put funds you
cannot afford to lose in one.

## Philosophy

1. The right approach is the most minimal change that produces a trustworthy early warning.
2. Weak curves only ever protect coins whose owners chose them.
3. Canaries are a measurement, not a defence, and should break first.
4. Making use of a weak-curve canary should not require users to adopt new, unrelated
   assumptions or rules.

## Details

Washstone is a simple proposal that implements three changes in Bitcoin, in one soft fork:

1. **Personal canaries**: a weak-curve leaf anyone can add to a script tree or use on
   its own. Nothing stops a user from choosing weak crypto for their own coins; Washstone
   makes it a supported, standard choice. Uses include a tripwire leaf beside real
   leaves, a dust canary you watch yourself, and public monitoring of known canary
   addresses.
2. **`secp160k1` and `secp192k1` signature verification** in `CHECKSIG` et al. in
   tapscript, using a Schnorr-based scheme, selected by public key size (a 21-byte key
   selects 160k1; a 25-byte key selects 192k1).
3. **Publicly funded canaries**: the BIP pins one canonical NUMS public key per curve,
   derived from a published string by hash-to-curve (try-and-increment on SHA-256), so
   nobody can know its private key unless they solve the discrete logarithm. Anyone can
   fund it, whoever finds the key spends it with the verification from change 2, and the
   larger the balance the larger the prize. This needs no new consensus rule beyond the
   curves; it is specification and test vectors, which is why it is built into the same
   soft fork. Options that avoid a soft fork are in the [addendum](#addendum).

There will be no other major changes included in the proposal.

Soft-fork note: in current tapscript (BIP-342) a public key of any size other than 32
bytes is an *unknown type* whose signature check **succeeds**. Canary leaves are
therefore spendable by anyone today, which is why this is a consensus proposal.

## Roadmap

- Develop initial implementation and any accompanying BIPs
    - BIPs: [`bitcoin-washstone/bips`](https://github.com/bitcoin/bips/compare/master...bitcoin-washstone:bips:secp160k1-secp192k1)
    - Implementation: [`bitcoin-washstone/bitcoin`](https://github.com/bitcoin-washstone/bitcoin/tree/secp160k1-secp192k1)
- Test comprehensively (test vectors, signet with live canaries and bounties)
- Wait for more information / community consensus

## Differences from Hashstone {#whats-different}

[Hashstone](https://hashstone.org) is a soft-fork design that prepares for a possible
secp256k1 weakness by adding hash-based and larger-curve signature options.

Washstone has the same shape but the opposite curve direction, and there are a number of
philosophical differences that are important to highlight.

### Weak curves, not strong ones

Hashstone adds `secp521r1` for users who want more security. Washstone adds
`secp160k1` and `secp192k1` for users, or the public, who want an early signal.

For a generic attack the work is about 2^80 operations for `secp160k1`, 2^96 for
`secp192k1` and 2^128 for `secp256k1`. For quantum attacks, Shor's algorithm resource
estimates grow with curve bit length, so small curves fall to smaller machines first.

A solve is a **measurement**. A brute-force solve of `secp160k1` does not by itself mean
secp256k1 is broken; a published *method* that is not generic brute force would be the
alarming case.

### Familiar verification opcodes

Washstone follows Hashstone's approach: we "overload" `CHECKSIG` to differentiate
verification behavior based on public key size. Hashstone uses a 66-byte key for 521r;
Washstone uses a 21-byte key for 160k1 and a 25-byte key for 192k1. No new dedicated
opcode is needed, and all changes are backwards compatible to a P2TR environment.

### Why not just stay on existing output types?

Staying put gives no signal. On existing output types there is no standard, consensus
safe way to hold a weak-curve canary. Today's unknown key sizes are anyone-can-spend, and
secp256k1 canaries with small key spaces only measure brute-force reach, not curve
progress.

### A simpler path

We believe that simply giving users two additional ECC options in the familiar Bitcoin
script context has a number of benefits: it simplifies this change, wallet implementors
retain optionality, and the public bounty comes for free from the same rules.

## Implementation philosophy {#implementation}

We will prepare an implementation of the proposal based upon the Bitcoin Core
repository, structured like Hashstone's so the diffs can be compared directly.

## Addendum: alternatives without a soft fork {#addendum}

The main proposal bundles the public bounty into the soft fork. None of these replaces
it, since personal canaries on these curves need the fork regardless.

- **Hash-locked puzzle bounty.** Lock coins to a script a solver can open only by
  revealing a discrete-log solution using existing opcodes. Likely not expressible
  without new opcodes.
- **Signet first.** Run the full design on a custom signet: zero consensus risk, no real
  value at stake.
- **Off-chain bounty.** A publicly funded prize claimed by publishing a key, with escrow
  or a multisig committee. Works today but needs trust.
- **Existing-curve canaries.** Deliberately low-entropy secp256k1 keys. Measures
  brute-force reach only.
- **Sidechain or testnet canaries.** Weak-curve outputs on a chain that can adopt new
  verification without Bitcoin consensus.

## Links

Code and documentation artifacts are currently in flux. Nothing below is deployed to
mainnet.

- [`bitcoin-washstone/bitcoin`](https://github.com/bitcoin-washstone/bitcoin/tree/secp160k1-secp192k1):
  the implementation, a branch of Bitcoin Core
- [`bitcoin-washstone/bips`](https://github.com/bitcoin/bips/compare/master...bitcoin-washstone:bips:secp160k1-secp192k1):
  draft BIPs (what differs from upstream)
    - [`bip-washstone-schnorr`](https://github.com/bitcoin-washstone/bips/blob/secp160k1-secp192k1/bip-washstone-schnorr.md): Schnorr
      signatures over secp160k1 and secp192k1, with test vectors
    - [`bip-washstone-tapscript`](https://github.com/bitcoin-washstone/bips/blob/secp160k1-secp192k1/bip-washstone-tapscript.md): canary keys in
      tapscript, validation weight and the bounty keys
- SEC 2 ([v2.0](https://www.secg.org/sec2-v2.pdf) for `secp192k1`, [v1.0](https://www.secg.org/SEC2-Ver-1.0.pdf)
  for `secp160k1`, which v2.0 dropped): the curve parameters
- [BIP-360](https://github.com/bitcoin/bips/blob/master/bip-0360.mediawiki): P2MR, which
  canary leaves compose with
- [Hashstone](https://hashstone.org): the proposal this one mirrors
- [Waystone proposal](https://delvingbitcoin.org/t/waystone-bitcoin-cryptography-upgrade-proposal/3789):
  the Delving Bitcoin thread Hashstone responds to
- [GitHub](https://github.com/bitcoin-washstone): everything else

## Get involved

If you are an engineer with strong PoW on (or near) a Bitcoin implementation or
elliptic-curve cryptography, we'd love your help editing BIPs, testing implementations,
and building infrastructure. Get in touch.
