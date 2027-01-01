package carrier

import (
	"context"
	"encoding/json"
	"fmt"
	"io"
	"net/http"
)

// Depot is a place that receives parcels.
type Depot struct {
	Region string `json:"rgn"`
	Code   string `json:"cd"`
	Open   bool   `json:"is_open"`
}

func (d Depot) String() string {
	return d.Region + "/" + d.Code
}

// Client calls the carrier's API.
type Client struct {
	base string
	http *http.Client
}

func NewClient(base string) *Client {
	return &Client{base: base, http: http.DefaultClient}
}

// Depots lists every depot of the carrier.
func (c *Client) Depots(ctx context.Context) ([]Depot, error) {
	body, err := c.get(ctx, "/v2/depots")
	if err != nil {
		return nil, err
	}
	var depots []Depot
	if err := json.Unmarshal(body, &depots); err != nil {
		return nil, fmt.Errorf("decoding depots: %w", err)
	}
	return depots, nil
}

// Key returns the signing key of a depot.
func (c *Client) Key(ctx context.Context, depot Depot) ([]byte, error) {
	return c.get(ctx, "/v2/depots/"+depot.String()+"/key")
}

func (c *Client) get(ctx context.Context, path string) ([]byte, error) {
	request, err := http.NewRequestWithContext(ctx, http.MethodGet, c.base+path, nil)
	if err != nil {
		return nil, err
	}
	response, err := c.http.Do(request)
	if err != nil {
		return nil, err
	}
	defer response.Body.Close()
	if response.StatusCode != http.StatusOK {
		return nil, fmt.Errorf("carrier answered %s to %s", response.Status, path)
	}
	return io.ReadAll(response.Body)
}
