"""Tests for shell-trap."""
import pytest
from shell_trap import ShellTrap, Classification, ComplicationLevel


def test_classify_specialist():
    trap = ShellTrap()
    trap.add_signal("deep-agent", capabilities=["rust"], domain_depth=5)
    assert trap.classify("deep-agent") == Classification.SPECIALIST


def test_classify_scout():
    trap = ShellTrap()
    trap.add_signal("scout", capabilities=["search", "explore", "map"])
    assert trap.classify("scout") == Classification.SCOUT


def test_classify_generalist():
    trap = ShellTrap()
    trap.add_signal("gen", capabilities=["a","b","c","d","e"], domain_depth=1)
    assert trap.classify("gen") == Classification.GENERALIST


def test_score_high_quality():
    trap = ShellTrap()
    trap.add_signal("good", output_quality=0.9, reliability=0.9, uniqueness=0.8, domain_depth=4)
    s = trap.score("good")
    assert s > 0.7


def test_capture_cycle():
    trap = ShellTrap()
    trap.add_signal("cap1", capabilities=["search", "nlp"],
                    output_quality=0.8, reliability=0.7, uniqueness=0.6, domain_depth=3)
    result = trap.capture("cap1")
    assert result.captured
    assert result.classification == Classification.SPECIALIST
    assert len(result.assets) == 3  # 2 capabilities + 1 room


def test_reject_low_score():
    trap = ShellTrap()
    trap.min_score = 0.8
    trap.add_signal("weak", output_quality=0.1, reliability=0.1, uniqueness=0.1)
    result = trap.capture("weak")
    assert not result.captured


def test_fleet_captures():
    trap = ShellTrap()
    trap.add_signal("a", capabilities=["x"], output_quality=0.9)
    trap.add_signal("b", capabilities=["y"], output_quality=0.1)
    results = trap.fleet_captures()
    assert len(results) == 2
    stats = trap.stats()
    assert stats["registered"] == 2


def test_complication_adversarial():
    trap = ShellTrap()
    trap.add_signal("hostile", resistance=0.9, coherence=0.5)
    assert trap.complicate("hostile") == ComplicationLevel.ADVERSARIAL
