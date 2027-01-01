package label

import (
	"errors"

	"example.com/labels/internal/carrier"
)

var ErrNoDepot = errors.New("no depot serves this region")

// Choose picks the depot a parcel is labelled for: the first open one in its region.
func Choose(depots []carrier.Depot, region string) (carrier.Depot, error) {
	for _, depot := range depots {
		if depot.Region == region && depot.Open {
			return depot, nil
		}
	}
	return carrier.Depot{}, ErrNoDepot
}
