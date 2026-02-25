WHAT THIS PROJECT DO ?

This project is a simple secure transaction workflow system that simulates how real financial systems process approvals before completing a transaction. Instead of allowing a transaction to be completed immediately, it must first be created, then approved by at least two people, and only then it can be signed and finalized. This ensures that no single person can directly complete sensitive operations, which reflects how real enterprise systems enforce control and accountability.

Internally, when a user sends a request (like creating or approving a transaction), the system stores the data in the database and also creates an audit record for every action performed. Each audit record is linked to the previous one using a cryptographic hash. This creates a chain of records, so if someone tries to modify an old record in the database, the chain will break and the system can detect that something was changed. The hashing does not hide the data, but it ensures the history cannot be secretly altered.

The purpose of this hashing mechanism is not to encrypt data or prevent database access, but to ensure integrity. If someone manually modifies an old audit record in the database, its hash would no longer match the stored chain, and the integrity of the system could be verified as broken. 

EX:

You create a transaction with:
{
Amount: 1000
Description: Vendor Payment
}
----------------------------------------------------------------------------------
-->> Step 1: Transaction Created

System saves transaction.
Now audit log is created.

** What gets stored in AuditLog table?

transaction_id = 1
action = "Transaction created"
prev_hash = 0

** Now system generates hash:
hash = SHA256("1Transaction created<timestamp>0")
Let’s say result is:
hash = H1

** So database stores:
-----------------------------------------------
id | action	             | prev_hash	| hash

1  | Transaction created |	0           |	H1
------------------------------------------------
----------------------------------------------------------------------------------
-->> Step 2: First Approval

User approves transaction.
Now system creates another log.

It first looks at last log.
Last log hash = H1
So:
prev_hash = H1
Now new hash is generated:
hash = SHA256("1Approved by Alice<timestamp>H1")

Suppose result is:
hash = H2
Now database stores:
----------------------------------------------------
id	|action.             |	prev_hash	| new hash. 
1   |Transaction created |	0	        | H1
2	|Approved by Alice	 |  H1	        | H2
----------------------------------------------------
----------------------------------------------------------------------------------
-->> Step 3: Signing
System signs transaction.

It looks at last hash = H2
So:
prev_hash = H2
Generates:
hash = SHA256("1Transaction signed<timestamp>H2")
Suppose:
hash = H3
Now DB:
-------------------------------------------------
id |	action	       | prev_hash |	hash 
1  |Transaction created|    0	   |    H1
2  |Approved by Alice  |    H1	   |    H2
3  |Transaction signed |	H2	   |    H3
-------------------------------------------------

Say,Suppose someone edits DB manually and changes:

Approved by Alice
to:
Approved by Hacker

Now,
The content of row 2 changed.
But stored hash is still H2.
If we recompute:
SHA256("1Approved by Hacker<timestamp>H1")
That gives NEW_HASH ≠ H2
So mismatch detected.
Also:
Row 3 still has prev_hash = H2
But row 2’s actual hash has changed.
Chain broken.
---------------------------------------------------------------------------------

In simple terms, the project combines layered backend architecture (routes, services, models), controlled business logic (multi-step approval before signing), digital signature simulation, and blockchain-inspired hash chaining to create a structured, secure, and tamper-evident transaction processing system.

Overall, the goal of the project is to demonstrate structured backend design, controlled workflow management, digital signing simulation, and tamper-evident audit logging — similar to how secure banking or enterprise approval systems work.