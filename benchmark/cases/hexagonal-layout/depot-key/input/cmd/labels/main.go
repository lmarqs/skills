package main

import (
	"context"
	"fmt"
	"log"
	"os"

	"example.com/labels/internal/carrier"
	"example.com/labels/internal/label"
)

func main() {
	if len(os.Args) != 3 {
		log.Fatal("usage: labels <region> <parcel>")
	}
	ctx := context.Background()
	client := carrier.NewClient(os.Getenv("CARRIER_URL"))

	depots, err := client.Depots(ctx)
	if err != nil {
		log.Fatal(err)
	}
	depot, err := label.Choose(depots, os.Args[1])
	if err != nil {
		log.Fatal(err)
	}
	signature, err := label.NewSigner(client).Sign(ctx, depot, os.Args[2])
	if err != nil {
		log.Fatal(err)
	}
	fmt.Println(depot, signature)
}
