"""Auto-generated template for bit-flip-code.

Migrated to four-axis model. QASM inlined so the sandbox (no file/network
access) can execute it without reading circuit.qasm at runtime.
"""


_QASM = "OPENQASM 2.0;\ninclude \"qelib1.inc\";\n// Bit-flip (repetition) code: encode |+> and correct one X error\nqreg q[3];\ncreg c[1];\n// Prepare logical |+> on data qubit q[0]\nh q[0];\n// Encode: spread to q[1] and q[2]\ncx q[0],q[1];\ncx q[0],q[2];\n// Simulate a bit-flip error on q[1]\nx q[1];\n// Syndrome extraction and majority-vote correction\ncx q[0],q[1];\ncx q[0],q[2];\nccx q[1],q[2],q[0];\n// Decode: measure logical qubit\nh q[0];\nmeasure q[0] -> c[0];\n"


class AlgorithmTemplate:

    def build(self, input_data, ctx):
        return {
            "type": "circuit",
            "qasm_code": _QASM,
        }

    def interpret(self, raw_result, input_data):
        counts = raw_result.get("counts", {})
        total = sum(counts.values()) or 1
        probabilities = {state: c / total for state, c in counts.items()}
        return {
            "counts": counts,
            "probabilities": probabilities,
            "total_shots": total,
        }
