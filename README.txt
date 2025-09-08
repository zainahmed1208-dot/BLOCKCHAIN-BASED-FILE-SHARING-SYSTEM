# Blockchain-Based File Sharing System

A secure, decentralized file-sharing platform that leverages **blockchain** and **IPFS** to enable encrypted peer-to-peer file exchange with integrity, traceability, and fine-grained access control.

---

##  Key Features

-  **End-to-End Encryption & AES**
  Files are encrypted using AES before being stored, ensuring only authorized users can access content.  
  Similar to other systems that use AES and SHA-256 for file protection :contentReference[oaicite:0]{index=0}.

-  **Decentralized Storage (IPFS)**
  Files are uploaded to IPFS and identified by their content hash, providing efficient storage without overloading the blockchain :contentReference[oaicite:1]{index=1}.

-  **Blockchain Metadata Layer**
  Only file metadata (IPFS hash, sender, receiver identities, timestamps) are recorded on-chain to guarantee immutability and auditability :contentReference[oaicite:2]{index=2}.

-  **Permissioned P2P Network**
  A peer-to-peer network (e.g., via socket programming) ensures only authenticated nodes can participate, preserving privacy and control :contentReference[oaicite:3]{index=3}.

-  **File Integrity & Traceability**
  SHA-256 hashing ensures file authenticity. Every transaction is logged on the blockchain for a verifiable history :contentReference[oaicite:4]{index=4}.

---

##  Project Architecture Overview

