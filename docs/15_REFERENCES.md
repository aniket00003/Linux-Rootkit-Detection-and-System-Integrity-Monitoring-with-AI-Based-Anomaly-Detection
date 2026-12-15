# 15 · Source register

Reviewed on 16 December 2026. References establish background and design limits. Attach the actual package/build reference and dated run record when reporting an observed result.

| ID | Primary source or maintainer documentation | Use |
|---|---|---|
| S01 | [procps · ps](https://man7.org/linux/man-pages/man1/ps.1.html) | Source used by the listing utility |
| S02 | [Linux kernel · procfs](https://docs.kernel.org/filesystems/proc.html) | Dynamic records, visibility and process identity |
| S03 | [Linux manual · proc_pid_stat](https://man7.org/linux/man-pages/man5/proc_pid_stat.5.html) | Process start time |
| S04 | [Linux manual · system calls](https://man7.org/linux/man-pages/man2/syscalls.2.html) | User-space requests and kernel services |
| S05 | [Linux upstream · native x86-64 syscall dispatch](https://github.com/torvalds/linux/blob/master/arch/x86/entry/syscall_64.c) | Role of the historical table. The main branch can change. |
| S06 | [Linux stable changelog · 6.8.5](https://cdn.kernel.org/pub/linux/kernel/v6.x/ChangeLog-6.8.5) | See commit 33257e28bf6d8691a040b7f1f5cd13997539f717 for the dispatch change. |
| S07 | [Kernel documentation · module signing](https://docs.kernel.org/admin-guide/module-signing.html) | Signature policy and validity |
| S08 | [kmod · lsmod](https://www.man7.org/linux/man-pages/man8/lsmod.8.html) | Inventory provenance |
| S09 | [Kernel documentation · taint flags](https://docs.kernel.org/admin-guide/tainted-kernels.html) | Interpretation and legitimate causes |
| S10 | [MITRE ATT&CK · T1014](https://attack.mitre.org/techniques/T1014/) | Rootkit definition and threat scope |
| S11 | [NIST · hash functions](https://csrc.nist.gov/projects/hash-functions) | SHA-256 and cryptographic properties |
| S12 | [GNU coreutils · sha256sum](https://man7.org/linux/man-pages/man1/sha256sum.1.html) | Digest checks |
| S13 | [Python · hashlib](https://docs.python.org/3/library/hashlib.html) | Standard library hashing |
| S14 | [Linux manual · PID namespaces](https://man7.org/linux/man-pages/man7/pid_namespaces.7.html) | Scope and visibility |
| S15 | [Linux manual · process status](https://man7.org/linux/man-pages/man5/proc_pid_status.5.html) | PID, PPID, thread and state fields |
| S16 | [Linux manual · wait](https://man7.org/linux/man-pages/man2/wait.2.html) | Exit and zombie processes |
| S17 | [Linux manual · execve](https://man7.org/linux/man-pages/man2/execve.2.html) | Replacement of a process image |
| S18 | [kmod · modinfo](https://man7.org/linux/man-pages/man8/modinfo.8.html) | Module file metadata |
| S19 | [NSA and FBI · Drovorub advisory](https://www.nsa.gov/Press-Room/Press-Releases-Statements/Press-Release-View/Article/2311407/nsa-and-fbi-expose-russian-previously-undisclosed-malware-drovorub-in-cybersecu/) | 2020 Linux case study |
| S20 | [ESET Research · Ebury](https://www.welivesecurity.com/en/eset-research/ebury-alive-unseen-400k-linux-servers-compromised-cryptotheft-financial-gain/) | 2024 campaign analysis |
| S21 | [CentOS Project · Stream 10 release notes](https://www.centos.org/centos10/) | Kernel series and platform notes |
| S22 | [Canonical · Ubuntu kernel lifecycle](https://ubuntu.com/kernel/lifecycle) | Ubuntu GA and HWE kernel tracks |
| S23 | [Python · sqlite3](https://docs.python.org/3/library/sqlite3.html) | Local persistence interface |
| S24 | [scikit-learn · evaluation metrics](https://scikit-learn.org/stable/modules/model_evaluation.html) | Classification metrics and conventions |
| S26 | [GitHub · diagrams in Markdown](https://docs.github.com/en/get-started/writing-on-github/working-with-advanced-formatting/creating-diagrams) | Mermaid rendering |
| S27 | [Mermaid · flowcharts](https://mermaid.js.org/syntax/flowchart.html) | Decision and process notation |
| S28 | [Mermaid · mind maps](https://mermaid.js.org/syntax/mindmap.html) | Hierarchical topic maps |
