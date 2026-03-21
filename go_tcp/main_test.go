package main

import (
	"bufio"
	"fmt"
	"net"
	"testing"
	"time"
)

func TestHandleEcho(t *testing.T) {
	client, server := net.Pipe()
	defer client.Close()
	done := make(chan struct{})
	go func() {
		handle(server)
		server.Close()
		close(done)
	}()
	_, err := fmt.Fprintf(client, "ping\n")
	if err != nil {
		t.Fatal(err)
	}
	br := bufio.NewReader(client)
	got, err := br.ReadString('\n')
	if err != nil {
		t.Fatal(err)
	}
	want := "ECHO: ping\n"
	if got != want {
		t.Fatalf("got %q want %q", got, want)
	}
	<-done
}

func TestListenFreePort(t *testing.T) {
	ln, err := net.Listen("tcp", "127.0.0.1:0")
	if err != nil {
		t.Fatal(err)
	}
	defer ln.Close()
	_ = ln.Addr().(*net.TCPAddr).Port
	time.Sleep(1 * time.Millisecond)
}
