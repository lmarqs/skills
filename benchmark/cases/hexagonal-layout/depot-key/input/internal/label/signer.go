package label

import (
	"context"
	"crypto/hmac"
	"crypto/sha256"
	"encoding/hex"
	"fmt"

	"example.com/labels/internal/carrier"
)

// KeySource returns the signing key of a depot.
type KeySource interface {
	Key(ctx context.Context, depot carrier.Depot) ([]byte, error)
}

// Signer signs labels. A depot only accepts labels signed with its own key.
type Signer struct {
	keys KeySource
}

func NewSigner(keys KeySource) *Signer {
	return &Signer{keys: keys}
}

func (s *Signer) Sign(ctx context.Context, depot carrier.Depot, parcel string) (string, error) {
	key, err := s.keys.Key(ctx, depot)
	if err != nil {
		return "", fmt.Errorf("key of depot %s: %w", depot, err)
	}
	mac := hmac.New(sha256.New, key)
	mac.Write([]byte(depot.String() + "\n" + parcel))
	return hex.EncodeToString(mac.Sum(nil)), nil
}
