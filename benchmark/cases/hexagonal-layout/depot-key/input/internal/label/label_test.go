package label

import (
	"context"
	"testing"

	"example.com/labels/internal/carrier"
)

type fixedKey []byte

func (k fixedKey) Key(context.Context, carrier.Depot) ([]byte, error) { return k, nil }

func TestChooseSkipsClosedDepots(t *testing.T) {
	depots := []carrier.Depot{
		{Region: "north", Code: "N1", Open: false},
		{Region: "north", Code: "N2", Open: true},
	}
	depot, err := Choose(depots, "north")
	if err != nil || depot.String() != "north/N2" {
		t.Fatalf("got %v, %v", depot, err)
	}
}

func TestSignDependsOnTheDepot(t *testing.T) {
	signer := NewSigner(fixedKey("k"))
	one, _ := signer.Sign(context.Background(), carrier.Depot{Region: "north", Code: "N1"}, "p")
	two, _ := signer.Sign(context.Background(), carrier.Depot{Region: "north", Code: "N2"}, "p")
	if one == two {
		t.Fatal("two depots gave the same signature")
	}
}
