"""Boundary tests for the overlay-only Master Gitea surface."""

import json
from pathlib import Path

import pytest

MASTER = Path(__file__).resolve().parents[1]
FABRIC = MASTER.parent
COMPOSE = MASTER / "configs/gitea/docker-compose.gitea.yml"
UNIT = MASTER / "systemd/sparknet-master-gitea.service"
SURFACE = MASTER / "manifests/gitea-surface.json"


@pytest.fixture
def compose():
    assert COMPOSE.exists(), "compose config is missing"
    return COMPOSE.read_text()


def test_compose_binds_only_overlay_address(compose):
    assert '"10.100.0.1:4230:3000"' in compose
    assert "0.0.0.0" not in compose
    assert "4230" in compose


def test_compose_has_no_authority_plane_mounts(compose):
    forbidden = [
        "signer",
        "/key",
        "role-vault",
        "home-vault",
        "docker.sock",
        "/var/run/docker",
        "/mnt/knowledge/home",
    ]
    for needle in forbidden:
        assert needle not in compose, f"forbidden mount or path: {needle}"


def test_compose_disables_ssh_and_registration(compose):
    assert 'GITEA__server__START_SSH_SERVER: "false"' in compose
    assert 'GITEA__service__DISABLE_REGISTRATION: "true"' in compose
    assert 'GITEA__server__ROOT_URL: "http://10.100.0.1:4230/"' in compose


def test_systemd_unit_orders_after_docker_and_wireguard():
    assert UNIT.exists(), "systemd unit is missing"
    unit = UNIT.read_text()
    assert "After=docker.service" in unit
    assert "After=sparknet-master-wireguard-anchor.service" in unit
    assert "sparknet-master-gitea" in unit


def test_pause_manifest_contains_unit_on_master_host_only():
    manifest = json.loads((FABRIC / "sparknet-pause.json").read_text())
    agx32 = manifest["hosts"]["agx32"]
    agx64 = manifest["hosts"]["agx64"]
    assert "sparknet-master-gitea.service" in agx32["system_units"]
    assert "sparknet-master-gitea" in agx32["containers"]
    assert "sparknet-master-gitea.service" not in agx64["system_units"]
    assert "sparknet-master-gitea" not in agx64["containers"]


@pytest.mark.parametrize(
    "path",
    [
        FABRIC / "contracts/ports.json",
        FABRIC / "gospark/spec/sparknet/ports.json",
    ],
)
def test_port_contract_is_overlay_only(path):
    ports = json.loads(path.read_text())["ports"]
    entry = ports["4230"]
    assert entry["bound_by"] == "master"
    assert entry["binds_to"] == "10.100.0.1"
    assert entry["overlay_only"] is True
    assert entry["service"] == "git-forge"
    assert entry["implementation_state"] == "spec-only"


def test_surface_manifest_declares_overlay_only_topology():
    assert SURFACE.exists(), "surface manifest is missing"
    surface = json.loads(SURFACE.read_text())
    assert surface["bind"] == "10.100.0.1:4230"
    assert surface["public"] is False
    assert surface["mounts"] == []
