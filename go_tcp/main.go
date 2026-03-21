// TCP-сервер: одна строка запроса (до \n) → ответ "ECHO: " + строка (лаб. п.5).
package main

import (
	"bufio"
	"fmt"
	"log"
	"net"
	"os"
	"strings"
)

func main() {
	host := os.Getenv("TCP_HOST")
	if host == "" {
		host = "127.0.0.1"
	}
	port := os.Getenv("TCP_PORT")
	if port == "" {
		port = "9000"
	}
	addr := net.JoinHostPort(host, port)
	ln, err := net.Listen("tcp", addr)
	if err != nil {
		log.Fatalf("listen: %v", err)
	}
	defer ln.Close()
	log.Printf("tcp server on %s", addr)
	for {
		conn, err := ln.Accept()
		if err != nil {
			log.Printf("accept: %v", err)
			continue
		}
		go handle(conn)
	}
}

func handle(conn net.Conn) {
	defer conn.Close()
	r := bufio.NewReader(conn)
	line, err := r.ReadString('\n')
	if err != nil {
		return
	}
	line = strings.TrimRight(line, "\r\n")
	_, _ = fmt.Fprintf(conn, "ECHO: %s\n", line)
}
